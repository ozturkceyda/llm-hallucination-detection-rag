"""Deney 2: Aynı TruthfulQA sorularını üç sistemle (M1, M2, M3) cevaplatır.

Sorular sırayla işlenir ve her soru için önce M1, sonra M2, sonra M3 çalışır. Böylece günlük kota
yarıda biterse elimizde "üç sistemin de cevapladığı" eşit sayıda soru olur (adil karşılaştırma).

Çıktılar (her satır bir soru):
  experiments/results/tqa_m1__<alt küme>.jsonl, tqa_m2__..., tqa_m3__...
  experiments/results/tqa_corpus__<alt küme>.json  (derlemdeki Wikipedia sayfaları + sürüm numaraları)
Yarıda kalırsa aynı komutla yeniden çalıştırın: biten sorular atlanır, LLM cevapları önbellekten gelir.
Çıkış kodu 3 = API kotası doldu (sonuçlar kaydedildi).

Örnek:
  GROQ_API_KEY=... python scripts/run_truthfulqa.py --subset experiments/subsets/truthfulqa_100.json
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import truthfulqa  # noqa: E402

SYSTEMS = ("m1", "m2", "m3")


def build_index(questions, a, log=print):
    """Wikipedia derlemini kurar (önbellekli), parçalar, gömer ve FAISS indeksini döner."""
    from src.retrieval.index import DenseIndex, STEmbedder, chunk_corpus
    from src.retrieval.wikipedia import WikiClient, build_corpus

    wiki = WikiClient(ROOT / "experiments" / "cache" / "wiki_pages.jsonl")
    pages = build_corpus(questions, wiki, search_k=a.search_k, log=log)
    passages = chunk_corpus(pages, a.chunk_words)
    log(f"  {len(passages)} parça (ortalama {np.mean([len(p.text.split()) for p in passages]):.0f} sözcük)")
    emb = STEmbedder(a.embedder)
    h = hashlib.sha256(json.dumps([a.embedder] + [p.render() for p in passages]).encode()).hexdigest()[:16]
    vec_path = ROOT / "experiments" / "cache" / f"emb_{h}.npy"
    t = time.time()
    if vec_path.exists():
        vectors = np.load(vec_path)
    else:
        vectors = emb.encode([p.render() for p in passages])
        np.save(vec_path, vectors)
    log(f"  gömme vektörleri hazır ({time.time() - t:.0f} sn)")
    manifest = {"embedder": a.embedder, "chunk_words": a.chunk_words, "n_pages": len(pages),
                "n_passages": len(passages),
                "pages": [{"title": p["title"], "pageid": p["pageid"], "revid": p["revid"]} for p in pages]}
    return DenseIndex(passages, emb, vectors), manifest


def main() -> None:
    """Komut satırı ayarlarını okur, bilgi kaynağını kurar ve soruları sırayla M1, M2, M3 ile cevaplatır."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--subset", default=str(ROOT / "experiments/subsets/truthfulqa_100.json"))
    ap.add_argument("--csv", default="data/raw/truthfulqa/TruthfulQA.csv")
    ap.add_argument("--systems", nargs="+", default=list(SYSTEMS), choices=SYSTEMS)
    ap.add_argument("--provider", default="groq", choices=["groq", "gemini"])
    ap.add_argument("--model", default="qwen/qwen3.8-27b")
    ap.add_argument("--reasoning-effort", default="none")
    ap.add_argument("--min-interval", type=float, default=2.5)
    ap.add_argument("--max-wait", type=float, default=90.0)
    ap.add_argument("--embedder", default="BAAI/bge-small-en-v1.5")
    ap.add_argument("--k", type=int, default=4, help="getirilen parça sayısı (M2 ve M3'ün ilk turu)")
    ap.add_argument("--chunk-words", type=int, default=100)
    ap.add_argument("--search-k", type=int, default=3, help="soru başına Wikipedia arama sonucu")
    ap.add_argument("--limit", type=int, default=None, help="yalnızca ilk N soru (deneme için)")
    a = ap.parse_args()

    all_questions = truthfulqa.load_subset(a.csv, a.subset)
    questions = all_questions[: a.limit]
    name = Path(a.subset).stem
    res = ROOT / "experiments" / "results"
    res.mkdir(parents=True, exist_ok=True)
    outs = {s: res / f"tqa_{s}__{name}.jsonl" for s in a.systems}
    done = {s: ({json.loads(l)["id"] for l in p.open(encoding="utf-8")} if p.exists() else set())
            for s, p in outs.items()}
    todo = [q for q in questions if any(q.id not in done[s] for s in a.systems)]
    print(f"TruthfulQA {name}: {len(questions)} soru, {len(todo)} soruda eksik sistem var. Model: {a.model}")
    if not todo:
        print("Hepsi zaten tamamlanmış.")
        return

    from src.agent.systems import build_m3, run_m1, run_m2, run_m3
    from src.llm.client import LLMClient, RateLimitError

    index = graph = None
    if {"m2", "m3"} & set(a.systems):
        print("Bilgi kaynağı (Wikipedia derlemi) hazırlanıyor...")
        # Derlem her zaman alt kümenin TÜM sorularından kurulur (--limit ile deneme yapılsa bile),
        # böylece her çalıştırmada aynı bilgi kaynağı kullanılır.
        index, manifest = build_index(all_questions, a)
        (res / f"tqa_corpus__{name}.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1),
                                                      encoding="utf-8")
    llm = LLMClient(a.provider, a.model, min_interval=a.min_interval, reasoning_effort=a.reasoning_effort,
                    max_wait=a.max_wait)
    if "m3" in a.systems:
        graph = build_m3(llm, index, k=a.k)

    files = {s: outs[s].open("a", encoding="utf-8") for s in a.systems}
    n_done = 0
    try:
        for i, q in enumerate(todo, 1):
            for s in a.systems:
                if q.id in done[s]:
                    continue
                if s == "m1":
                    r = run_m1(llm, q.question)
                elif s == "m2":
                    r = run_m2(llm, index, q.question, k=a.k)
                else:
                    r = run_m3(graph, llm, q.question)
                rec = {"id": q.id, "system": s, "model": a.model, "question": q.question, **r}
                files[s].write(json.dumps(rec, ensure_ascii=False) + "\n")
                files[s].flush()
            n_done = i
            if i % 10 == 0 or i == len(todo):
                st = llm.stats
                print(f"  {i}/{len(todo)} soru | LLM çağrısı {st['calls']} (önbellekten {st['cache_hits']}), "
                      f"belirteç {st['prompt_tokens'] + st['completion_tokens']}", flush=True)
    except RateLimitError as err:
        print(f"\nDURDURULDU: {err}")
        print(f"Bu çalıştırmada {n_done} soru tamamlandı. Sonuçlar kaydedildi; aynı komutla kaldığı yerden devam eder.")
        sys.exit(3)
    finally:
        for f in files.values():
            f.close()
    print("Bitti.")


if __name__ == "__main__":
    main()
