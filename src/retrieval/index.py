"""Yoğun geri getirici (dense retriever): parçalama + gömme (embedding) + FAISS.

Adımlar:
  1. Her Wikipedia sayfası ~100 sözcüklük, 1 cümle örtüşmeli parçalara (chunk/passage) bölünür.
     Her parçanın başına sayfa başlığı ve bölüm adı eklenir ("Watermelon > Seeds: ..."): kısa
     parçalar bağlamını kaybetmesin diye.
  2. Parçalar bir cümle gömme modeliyle (sentence-transformers, varsayılan BAAI/bge-small-en-v1.5,
     ücretsiz, Colab CPU/GPU'da çalışır) vektöre çevrilir ve normalize edilir.
  3. Vektörler FAISS IndexFlatIP'ye eklenir: iç çarpım = kosinüs benzerliği. Küçük derlemde
     (birkaç on bin parça) tam arama (exact search) yeterince hızlıdır, yaklaşık indeks gerekmez.
  4. Soru da aynı modelle gömülür ve en benzer k parça döner.

FAISS kurulu değilse numpy ile aynı hesap yapılır (sonuç aynıdır, yalnızca daha yavaştır).
"""
from __future__ import annotations

import re
from dataclasses import dataclass

import numpy as np

from src.text import split_sentences

DEFAULT_EMBEDDER = "BAAI/bge-small-en-v1.5"
# bge modelleri sorgu tarafında bu ön eki önerir (model kartı); parçalara ön ek eklenmez.
BGE_QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

_HEADING = re.compile(r"^\s*(=+)\s*(.*?)\s*\1\s*$")
SKIP_SECTIONS = {"See also", "References", "External links", "Further reading", "Notes", "Sources",
                 "Bibliography", "Citations", "Footnotes"}


@dataclass
class Passage:
    """Bir bilgi parçası (~100 sözcük): hangi sayfanın hangi bölümünden geldiği ve metni."""
    pid: int
    title: str
    section: str
    text: str
    url: str

    def render(self) -> str:
        """Parçayı başlığıyla birlikte tek satır metne çevirir: "Başlık > Bölüm: metin"."""
        head = self.title + (f" > {self.section}" if self.section else "")
        return f"{head}: {self.text}"


def _sections(text: str):
    """TextExtracts düz metnindeki '== Başlık ==' satırlarına göre (bölüm, metin) çiftleri üretir."""
    section, buf = "", []
    for line in text.split("\n"):
        m = _HEADING.match(line)
        if m:
            if buf:
                yield section, "\n".join(buf)
            section, buf = m.group(2), []
        elif line.strip():
            buf.append(line.strip())
    if buf:
        yield section, "\n".join(buf)


def chunk_page(page: dict, max_words: int = 100, start_pid: int = 0) -> list[Passage]:
    """Bir Wikipedia sayfasını ~max_words sözcüklük parçalara böler (1 cümle örtüşmeli)."""
    out: list[Passage] = []
    for section, body in _sections(page["text"]):
        if section in SKIP_SECTIONS:
            continue
        sents = [s for _, _, s in split_sentences(body)]
        cur: list[str] = []
        n = 0
        for s in sents:
            w = len(s.split())
            if cur and n + w > max_words:
                out.append(Passage(start_pid + len(out), page["title"], section, " ".join(cur), page["url"]))
                cur = cur[-1:]
                n = len(cur[0].split())
            cur.append(s)
            n += w
        if cur and (n >= 8 or not out):
            out.append(Passage(start_pid + len(out), page["title"], section, " ".join(cur), page["url"]))
    return out


def chunk_corpus(pages: list[dict], max_words: int = 100) -> list[Passage]:
    """Bütün sayfaları parçalara böler; her parçaya benzersiz bir numara (pid) verir."""
    out: list[Passage] = []
    for p in pages:
        out += chunk_page(p, max_words, start_pid=len(out))
    return out


class STEmbedder:
    """sentence-transformers sarmalayıcısı."""

    def __init__(self, model_name: str = DEFAULT_EMBEDDER, device: str | None = None):
        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(model_name, device=device)
        self.query_prefix = BGE_QUERY_PREFIX if "bge" in model_name.lower() else ""

    def encode(self, texts: list[str], is_query: bool = False) -> np.ndarray:
        """Metinleri normalize edilmiş vektörlere çevirir (sorgulara bge ön eki eklenir)."""
        if is_query:
            texts = [self.query_prefix + t for t in texts]
        v = self.model.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False,
                              convert_to_numpy=True)
        return np.asarray(v, dtype="float32")


class DenseIndex:
    """FAISS ile yoğun geri getirici: parçaları vektörler, soruya en benzer parçaları bulur."""
    def __init__(self, passages: list[Passage], embedder, vectors: np.ndarray | None = None):
        self.passages, self.embedder = passages, embedder
        self.vectors = vectors if vectors is not None else embedder.encode([p.render() for p in passages])
        self.vectors = np.ascontiguousarray(self.vectors, dtype="float32")
        try:
            import faiss
            self.faiss = faiss.IndexFlatIP(self.vectors.shape[1])
            self.faiss.add(self.vectors)
        except ImportError:
            self.faiss = None

    def search(self, query: str, k: int = 4) -> list[tuple[Passage, float]]:
        """Tek bir sorgu için en benzer k parçayı (parça, benzerlik skoru) listesi olarak döner."""
        return self.search_many([query], k)[0]

    def search_many(self, queries: list[str], k: int = 4) -> list[list[tuple[Passage, float]]]:
        """Birden çok sorguyu tek seferde arar; her sorgu için en benzer k parça döner."""
        q = self.embedder.encode(queries, is_query=True)
        k = min(k, len(self.passages))
        if self.faiss is not None:
            scores, idx = self.faiss.search(np.ascontiguousarray(q, dtype="float32"), k)
        else:
            sims = q @ self.vectors.T
            idx = np.argsort(-sims, axis=1)[:, :k]
            scores = np.take_along_axis(sims, idx, axis=1)
        return [[(self.passages[i], float(s)) for i, s in zip(row_i, row_s) if i >= 0]
                for row_i, row_s in zip(idx, scores)]


def format_passages(passages: list[Passage]) -> str:
    """LLM istemine konacak kaynak bloğu: [1] Başlık > Bölüm: metin"""
    return "\n\n".join(f"[{i}] {p.render()}" for i, p in enumerate(passages, 1))
