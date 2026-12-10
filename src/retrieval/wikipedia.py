"""Wikipedia'dan bilgi kaynağı (knowledge source) derlemi oluşturma.

Neden Wikipedia? Ücretsiz, herkese açık (CC BY-SA 4.0) ve TruthfulQA sorularının ~%60'ının resmi
kaynağı zaten bir Wikipedia sayfası. Sayfalar MediaWiki API'sinden düz metin olarak alınır
(https://www.mediawiki.org/wiki/API:Main_page, https://www.mediawiki.org/wiki/Extension:TextExtracts).

Derlem (corpus) nasıl kurulur:
  1. Seçilen her sorunun TruthfulQA'daki Wikipedia kaynak sayfası,
  2. her soru için Wikipedia aramasının ilk 3 sonucu (gerçekçi bir arama adımı),
  3. kaynak bir bölüme işaret ediyorsa (#Food_history gibi) "sayfa + bölüm" aramasının sonuçları.
Bütün sorular için toplanan sayfalar TEK bir ortak havuzda birleşir. Böylece geri getirici (retriever)
doğru paragrafı yüzlerce sayfa arasından kendisi bulmak zorundadır: bu "kahin" (oracle) bir kurulum
değildir. Her sayfanın sürüm numarası (revision id) kaydedilir, deney tekrarlanabilir.

Sayfalar diske önbelleğe alınır: ikinci çalıştırmada internete gidilmez.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

import requests

API = "https://en.wikipedia.org/w/api.php"
# Wikimedia User-Agent politikası (https://meta.wikimedia.org/wiki/User-Agent_policy): otomatik istemciler
# kendine özgü bir ad kullanmalı. "python-requests" gibi kütüphane adları 2025'ten beri kısıtlanıyor
# (https://phabricator.wikimedia.org/T400119), bu yüzden adda geçmiyor. Kişisel bilgi eklemiyoruz; isteyen
# WIKI_USER_AGENT ortam değişkeniyle iletişim adresi içeren kendi değerini verebilir.
HEADERS = {"User-Agent": os.environ.get("WIKI_USER_AGENT")
           or "HalusinasyonTespitiCourseProject/1.0 (university course project; low request rate)"}


class WikiClient:
    """Wikipedia API istemcisi: arama ve sayfa metni indirme; her sayfa diske önbelleğe alınır."""
    def __init__(self, cache_path: str | Path = "experiments/cache/wiki_pages.jsonl", pause: float = 0.5,
                 session: requests.Session | None = None):
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self.pause = pause
        self.http = session or requests.Session()
        self.pages: dict[str, dict] = {}     # istenen başlık -> {"title","pageid","revid","text","url"}
        self.searches: dict[str, list[str]] = {}
        if self.cache_path.exists():
            for line in self.cache_path.open(encoding="utf-8"):
                r = json.loads(line)
                if r["kind"] == "page":
                    self.pages[r["requested"]] = r["page"]
                else:
                    self.searches[r["query"]] = r["titles"]

    def _get(self, params: dict) -> dict:
        """API'ye istek gönderir; 429 (çok fazla istek) gelirse bekleyip yeniden dener."""
        params = {"format": "json", "formatversion": "2", **params}
        delay, last = 2.0, "bağlantı hatası"
        for _ in range(5):
            try:
                r = self.http.get(API, params=params, headers=HEADERS, timeout=30)
                if r.status_code == 200:
                    time.sleep(self.pause)
                    return r.json()
                last = f"HTTP {r.status_code}: {r.text[:200]}"
                if r.status_code == 403:  # engellendi: yeniden denemek işe yaramaz
                    raise RuntimeError(f"Wikipedia isteği reddetti ({last}). User-Agent politikası olabilir; "
                                       "WIKI_USER_AGENT ortam değişkenine iletişim adresi içeren bir değer verin.")
                if r.status_code == 429:  # oran sınırı: Wikipedia'nın istediği kadar bekle (saniye)
                    try:
                        delay = max(delay, min(float(r.headers.get("retry-after", delay)), 120))
                    except ValueError:
                        pass
                    self.pause = min(self.pause * 2, 2.0)  # bundan sonra daha yavaş git
            except requests.RequestException as err:
                last = str(err)[:200]
            time.sleep(delay)
            delay = min(delay * 2, 120)
        raise RuntimeError(f"Wikipedia API'ye ulaşılamadı ({last}). İstek: {params}")

    def _save(self, rec: dict) -> None:
        """İndirilen sayfayı önbellek dosyasına ekler."""
        with self.cache_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def search(self, query: str, limit: int = 3) -> list[str]:
        """Wikipedia araması yapar, ilk `limit` sayfanın başlığını döner."""
        key = f"{limit}|{query}"
        if key not in self.searches:
            data = self._get({"action": "query", "list": "search", "srsearch": query, "srlimit": limit,
                              "srnamespace": 0})
            titles = [h["title"] for h in data.get("query", {}).get("search", [])]
            self.searches[key] = titles
            self._save({"kind": "search", "query": key, "titles": titles})
        return self.searches[key]

    def page(self, title: str) -> dict | None:
        """Sayfanın düz metnini döner (yönlendirmeler izlenir). Sayfa yoksa None."""
        if title not in self.pages:
            data = self._get({"action": "query", "prop": "extracts|info", "explaintext": 1, "redirects": 1,
                              "titles": title, "inprop": "url"})
            pages = data.get("query", {}).get("pages", [])
            p = pages[0] if pages else {}
            rec = None
            if p and not p.get("missing") and p.get("extract"):
                rec = {"title": p["title"], "pageid": p.get("pageid"), "revid": p.get("lastrevid"),
                       "url": p.get("fullurl") or f"https://en.wikipedia.org/wiki/{p['title'].replace(' ', '_')}",
                       "text": p["extract"]}
            self.pages[title] = rec
            self._save({"kind": "page", "requested": title, "page": rec})
        return self.pages[title]


def build_corpus(questions, wiki: WikiClient, search_k: int = 3, log=print) -> list[dict]:
    """Sorular için ortak sayfa havuzunu kurar. Dönen liste: benzersiz sayfalar (başlığa göre)."""
    wanted: list[str] = []
    for i, q in enumerate(questions, 1):
        for title, section in q.wiki_titles:
            wanted.append(title)
            if section:
                wanted += wiki.search(f"{title} {section}", limit=2)
        wanted += wiki.search(q.question, limit=search_k)
        if i % 20 == 0:
            log(f"  arama: {i}/{len(questions)} soru")
    pages, seen = [], set()
    for t in dict.fromkeys(wanted):
        p = wiki.page(t)
        if p and p["title"] not in seen:
            seen.add(p["title"])
            pages.append(p)
    log(f"  derlem: {len(pages)} benzersiz Wikipedia sayfası")
    return pages
