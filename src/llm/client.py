"""OpenAI uyumlu sohbet API'leri için küçük bir istemci (Groq, Gemini).

- API anahtarı ortam değişkeninden okunur (GROQ_API_KEY / GEMINI_API_KEY); koda yazılmaz.
- Her çağrı diske önbelleğe alınır: aynı istek ikinci kez kota harcamaz ve
  Colab oturumu koparsa kalan yerden devam edilir.
- Ücretsiz katmanlarda 429 (oran sınırı) sık görülür. Kısa beklemeler (dakikalık sınır) için
  bekleyip yeniden denenir; günlük kota dolduysa ya da API çok uzun bekleme isterse beklemek
  yerine RateLimitError fırlatılır, böylece betik o ana kadarki sonuçları koruyup temiz biçimde durur.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
from pathlib import Path

import requests

PROVIDERS = {
    "groq": {"base_url": "https://api.groq.com/openai/v1", "key_env": "GROQ_API_KEY"},
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai", "key_env": "GEMINI_API_KEY"},
}


class RateLimitError(RuntimeError):
    """Oran sınırına takıldık ve beklemek mantıklı değil (günlük kota ya da çok uzun bekleme)."""

    def __init__(self, message: str, daily: bool, wait_s: float | None):
        super().__init__(message)
        self.daily, self.wait_s = daily, wait_s


_DURATION = re.compile(r"(?:(\d+(?:\.\d+)?)h)?(?:(\d+(?:\.\d+)?)m(?!s))?(?:(\d+(?:\.\d+)?)s)?(?:(\d+(?:\.\d+)?)ms)?")


def parse_duration(text: str) -> float | None:
    """'1h2m3.5s', '7m12.5s', '33.6s', '530ms' gibi süreleri saniyeye çevirir."""
    m = _DURATION.fullmatch(text.strip())
    if not m or not any(m.groups()):
        return None
    h, mi, sec, ms = (float(g) if g else 0.0 for g in m.groups())
    return h * 3600 + mi * 60 + sec + ms / 1000


def describe_429(headers, body: str) -> tuple[bool, float | None, str]:
    """429 yanıtından (günlük mü, kaç saniye beklenmeli, API'nin mesajı) çıkarır.

    Groq: mesajda 'requests per day (RPD)' / 'tokens per day (TPD)' ve 'Please try again in 7m12.5s' geçer.
    Gemini: 'PerDay' içeren kota kimliği ve 'Please retry in 33.6s' geçer.
    """
    try:
        data = json.loads(body)
        err = (data[0] if isinstance(data, list) else data).get("error", {})
        msg = err.get("message") or body
    except (ValueError, AttributeError, IndexError):
        msg = body
    low = body.lower()
    daily = "per day" in low or "perday" in low or "(rpd)" in low or "(tpd)" in low
    wait = None
    m = re.search(r"(?:try again|retry) in ([\d.hms]+)", msg)
    if m:
        wait = parse_duration(m.group(1).rstrip("."))
    if wait is None and headers.get("retry-after"):
        try:
            wait = float(headers["retry-after"])
        except ValueError:
            pass
    return daily, wait, " ".join(msg.split())[:400]


def _fmt(seconds: float | None) -> str:
    """Saniyeyi okunur süreye çevirir (ör. "7 dk 12 sn")."""
    if seconds is None:
        return "bilinmiyor"
    seconds = int(seconds)
    h, rem = divmod(seconds, 3600)
    return f"{h} sa {rem // 60} dk" if h else f"{rem // 60} dk {rem % 60} sn"


class LLMClient:
    """Groq / Gemini sohbet API'si istemcisi: önbellek, oran sınırı yönetimi ve sayaçlar.

    Kullanım:
        llm = LLMClient("groq", "qwen/qwen3.8-27b", reasoning_effort="none")
        cevap = llm.chat([{"role": "user", "content": "Soru..."}])
    """
    def __init__(self, provider: str, model: str, cache_path: str | Path = "experiments/cache/llm_cache.jsonl",
                 max_retries: int = 6, min_interval: float = 0.0, reasoning_effort: str | None = None,
                 max_wait: float = 90.0):
        if provider not in PROVIDERS:
            raise ValueError(f"Desteklenen sağlayıcılar: {list(PROVIDERS)}")
        cfg = PROVIDERS[provider]
        self.provider, self.model, self.base_url = provider, model, cfg["base_url"]
        self.api_key = os.environ.get(cfg["key_env"])
        if not self.api_key:
            raise RuntimeError(f"{cfg['key_env']} ortam değişkeni tanımlı değil (Colab'da Secrets bölümüne ekleyin).")
        # max_wait: tek bir 429 için en fazla bu kadar saniye beklenir; API daha uzun isterse durulur.
        self.max_retries, self.min_interval, self.max_wait = max_retries, min_interval, max_wait
        # Akıl yürüten modellerde (gpt-oss, qwen3) düşünme belirteçleri kotayı hızla tüketir.
        # Groq'ta qwen için "none" düşünmeyi kapatır; gpt-oss için "low" en ucuz ayardır.
        self.reasoning_effort = reasoning_effort
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self._cache: dict[str, dict] = {}
        if self.cache_path.exists():
            for line in self.cache_path.open(encoding="utf-8"):
                r = json.loads(line)
                self._cache[r["key"]] = r
        self._last = 0.0
        # Sayaçlar: yanıt süresi ve maliyet ölçümü için. api_seconds yalnızca başarılı isteklerin
        # süresidir (oran sınırı beklemeleri hariç). Önbellekten gelen cevaplarda ilk ölçülen süre eklenir,
        # böylece Colab yeniden başlatılsa da raporlanan süre değişmez.
        self.stats = {"calls": 0, "cache_hits": 0, "api_seconds": 0.0, "prompt_tokens": 0, "completion_tokens": 0}

    def _count(self, rec: dict, hit: bool) -> None:
        """Sayaçları (çağrı, önbellek isabeti, süre, belirteç) günceller."""
        self.stats["calls"] += 1
        self.stats["cache_hits"] += int(hit)
        self.stats["api_seconds"] += float(rec.get("latency") or 0.0)
        usage = rec.get("usage") or {}
        self.stats["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
        self.stats["completion_tokens"] += int(usage.get("completion_tokens") or 0)

    def chat(self, messages: list[dict], temperature: float = 0.0, max_tokens: int = 512, sample_index: int = 0) -> str:
        """Tek bir cevap döner. Aynı istem için farklı örnekler gerekiyorsa sample_index değiştirilir."""
        key = hashlib.sha256(
            json.dumps([self.provider, self.model, messages, temperature, max_tokens, sample_index,
                        self.reasoning_effort],
                       ensure_ascii=False).encode()
        ).hexdigest()
        if key in self._cache:
            rec = self._cache[key]
            self._count(rec, hit=True)
            return rec["text"]
        text, latency, usage = self._request(messages, temperature, max_tokens)
        rec = {"key": key, "model": self.model, "text": text, "latency": round(latency, 3), "usage": usage}
        self._cache[key] = rec
        self._count(rec, hit=False)
        with self.cache_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return text

    def _request(self, messages, temperature, max_tokens) -> tuple[str, float, dict]:
        """API'ye asıl HTTP isteğini gönderir; 429 ve sunucu hatalarında bekleyip yeniden dener."""
        body = {"model": self.model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens}
        if self.reasoning_effort:
            body["reasoning_effort"] = self.reasoning_effort
            if self.model.startswith("openai/gpt-oss"):
                body["include_reasoning"] = False
        headers = {"Authorization": f"Bearer {self.api_key}"}
        delay = 2.0
        for attempt in range(self.max_retries):
            wait = self.min_interval - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = t0 = time.time()
            try:
                r = requests.post(f"{self.base_url}/chat/completions", json=body, headers=headers, timeout=120)
            except requests.RequestException:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            if r.status_code == 200:
                data = r.json()
                usage = {k: v for k, v in (data.get("usage") or {}).items() if k in ("prompt_tokens", "completion_tokens")}
                return data["choices"][0]["message"]["content"] or "", time.time() - t0, usage
            if r.status_code == 429:
                daily, wait, msg = describe_429(r.headers, r.text)
                if daily:
                    raise RateLimitError(f"Günlük kota doldu ({self.provider}/{self.model}). API'nin önerdiği bekleme: "
                                         f"{_fmt(wait)}. API mesajı: {msg}", daily=True, wait_s=wait)
                if wait is not None and wait > self.max_wait:
                    raise RateLimitError(f"Oran sınırı: API {_fmt(wait)} beklenmesini istiyor (sınır {int(self.max_wait)} sn). "
                                         f"API mesajı: {msg}", daily=False, wait_s=wait)
                wait = delay if wait is None else wait
                print(f"    429 (dakikalık sınır), {wait:.0f} sn bekleniyor... [{attempt + 1}/{self.max_retries}]", flush=True)
                time.sleep(wait + 0.5)
                delay = min(delay * 2, self.max_wait)
                continue
            if r.status_code in (500, 502, 503, 504):
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            hint = ""
            if r.status_code in (400, 404) and "model" in r.text.lower():
                hint = " -> Model adı geçersiz veya kaldırılmış olabilir; sağlayıcının model listesini kontrol edin."
            if r.status_code == 401:
                hint = " -> API anahtarı geçersiz; Colab Secrets'taki anahtarı ve 'Notebook access' ayarını kontrol edin."
            raise RuntimeError(f"API hatası {r.status_code}: {r.text[:300]}{hint}")
        raise RateLimitError(f"API çağrısı {self.max_retries} denemede başarısız oldu (oran sınırı veya sunucu hatası).",
                             daily=False, wait_s=None)
