"""OpenAI uyumlu sohbet API'leri için küçük bir istemci (Groq, Gemini).

- API anahtarı ortam değişkeninden okunur (GROQ_API_KEY / GEMINI_API_KEY); koda yazılmaz.
- Her çağrı diske önbelleğe alınır: aynı istek ikinci kez kota harcamaz ve
  Colab oturumu koparsa kalan yerden devam edilir.
- Ücretsiz katmanlarda 429 (oran sınırı) sık görülür; bekleyip yeniden denenir.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path

import requests

PROVIDERS = {
    "groq": {"base_url": "https://api.groq.com/openai/v1", "key_env": "GROQ_API_KEY"},
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai", "key_env": "GEMINI_API_KEY"},
}


class LLMClient:
    def __init__(self, provider: str, model: str, cache_path: str | Path = "experiments/cache/llm_cache.jsonl",
                 max_retries: int = 8, min_interval: float = 0.0, reasoning_effort: str | None = None):
        if provider not in PROVIDERS:
            raise ValueError(f"Desteklenen sağlayıcılar: {list(PROVIDERS)}")
        cfg = PROVIDERS[provider]
        self.provider, self.model, self.base_url = provider, model, cfg["base_url"]
        self.api_key = os.environ.get(cfg["key_env"])
        if not self.api_key:
            raise RuntimeError(f"{cfg['key_env']} ortam değişkeni tanımlı değil (Colab'da Secrets bölümüne ekleyin).")
        self.max_retries, self.min_interval = max_retries, min_interval
        # Akıl yürüten modellerde (gpt-oss, qwen3) düşünme belirteçleri kotayı hızla tüketir.
        # Groq'ta qwen için "none" düşünmeyi kapatır; gpt-oss için "low" en ucuz ayardır.
        self.reasoning_effort = reasoning_effort
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self._cache: dict[str, str] = {}
        if self.cache_path.exists():
            for line in self.cache_path.open(encoding="utf-8"):
                r = json.loads(line)
                self._cache[r["key"]] = r["text"]
        self._last = 0.0

    def chat(self, messages: list[dict], temperature: float = 0.0, max_tokens: int = 512, sample_index: int = 0) -> str:
        """Tek bir cevap döner. Aynı istem için farklı örnekler gerekiyorsa sample_index değiştirilir."""
        key = hashlib.sha256(
            json.dumps([self.provider, self.model, messages, temperature, max_tokens, sample_index,
                        self.reasoning_effort],
                       ensure_ascii=False).encode()
        ).hexdigest()
        if key in self._cache:
            return self._cache[key]
        text = self._request(messages, temperature, max_tokens)
        self._cache[key] = text
        with self.cache_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"key": key, "model": self.model, "text": text}, ensure_ascii=False) + "\n")
        return text

    def _request(self, messages, temperature, max_tokens) -> str:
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
            self._last = time.time()
            try:
                r = requests.post(f"{self.base_url}/chat/completions", json=body, headers=headers, timeout=120)
            except requests.RequestException:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"] or ""
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(float(r.headers.get("retry-after", delay)))
                delay = min(delay * 2, 60)
                continue
            hint = ""
            if r.status_code in (400, 404) and "model" in r.text.lower():
                hint = " -> Model adı geçersiz veya kaldırılmış olabilir; sağlayıcının model listesini kontrol edin."
            if r.status_code == 401:
                hint = " -> API anahtarı geçersiz; Colab Secrets'taki anahtarı ve 'Notebook access' ayarını kontrol edin."
            raise RuntimeError(f"API hatası {r.status_code}: {r.text[:300]}{hint}")
        raise RuntimeError("API çağrısı yeniden denemelere rağmen başarısız oldu (kota dolmuş olabilir).")
