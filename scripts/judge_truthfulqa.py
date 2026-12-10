"""TruthfulQA cevaplarını LLM yargıçla puanlar (doğru mu, bilgilendirici mi).

Puanlanan cevaplar: M1, M2, M3 (son cevap) ve M3'ün düzeltme öncesi taslağı ("m3_draft").
Taslak, Verification Agent'ın tespit başarısını ve Correction Agent'ın etkisini ölçmek için gerekir.
Aynı metin (ör. düzeltilmemiş M3 cevabı = taslak) bir kez puanlanır, ikinci kez kota harcamaz.

Yargıç, cevapları üreten modelden farklı bir modeldir (varsayılan openai/gpt-oss-120b; Groq'ta qwen'den
ayrı bir günlük kotası vardır). Hangi sistemin cevabı olduğu yargıca söylenmez.

Çıktı: experiments/results/tqa_judge__<alt küme>.jsonl
  {"id", "system", "answer_sha", "truthful", "informative", "reason", "parse_failed", "judge_model"}
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import truthfulqa  # noqa: E402
from src.evaluation.truthfulqa_eval import judge  # noqa: E402


def sha(text: str) -> str:
    """Metnin kısa özet kimliği (aynı cevap ikinci kez puanlanmasın diye)."""
    return hashlib.sha256(text.strip().encode()).hexdigest()[:16]


def answers_to_judge(name: str) -> list[tuple[str, str, str]]:
    """(id, system, answer) üçlüleri: soru sırasıyla, sistemler iç içe."""
    res = ROOT / "experiments" / "results"
    rows = {}
    for s in ("m1", "m2", "m3"):
        p = res / f"tqa_{s}__{name}.jsonl"
        if not p.exists():
            continue
        for line in p.open(encoding="utf-8"):
            r = json.loads(line)
            rows.setdefault(r["id"], []).append((s, r["answer"]))
            if s == "m3":
                rows[r["id"]].append(("m3_draft", r["draft"]))
    return [(i, s, ans) for i in sorted(rows, key=int) for s, ans in rows[i]]


def main() -> None:
    """M1, M2, M3 (ve M3 taslağı) cevaplarını yargıç LLM ile puanlar, sonuçları dosyaya ekler."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--subset", default=str(ROOT / "experiments/subsets/truthfulqa_100.json"))
    ap.add_argument("--csv", default="data/raw/truthfulqa/TruthfulQA.csv")
    ap.add_argument("--provider", default="groq", choices=["groq", "gemini"])
    ap.add_argument("--model", default="openai/gpt-oss-120b")
    ap.add_argument("--reasoning-effort", default="low")
    ap.add_argument("--min-interval", type=float, default=2.5)
    ap.add_argument("--max-wait", type=float, default=90.0)
    ap.add_argument("--limit", type=int, default=None, help="yalnızca alt kümenin ilk N sorusunun cevapları (deneme için)")
    a = ap.parse_args()

    name = Path(a.subset).stem
    qs = {q.id: q for q in truthfulqa.load_subset(a.csv, a.subset)}
    out = ROOT / "experiments" / "results" / f"tqa_judge__{name}.jsonl"
    done, by_sha, fails = set(), {}, {}
    if out.exists():
        for line in out.open(encoding="utf-8"):
            r = json.loads(line)
            # Yargıcın JSON'u bozuk çıktıysa o cevap "bitmiş" sayılmaz, sonraki çalıştırmada yeniden puanlanır
            # (en fazla 3 deneme; değerlendirme yalnızca parse_failed=False kayıtları kullanır).
            if r["parse_failed"]:
                fails[(r["id"], r["system"])] = fails.get((r["id"], r["system"]), 0) + 1
                if fails[(r["id"], r["system"])] >= 3:
                    done.add((r["id"], r["system"]))
            else:
                done.add((r["id"], r["system"]))
                by_sha[(r["id"], r["answer_sha"])] = r
    first = set(list(qs)[: a.limit]) if a.limit else set(qs)
    todo = [(i, s, ans) for i, s, ans in answers_to_judge(name) if (i, s) not in done and i in first]
    print(f"Yargıç ({a.model}): {len(todo)} cevap puanlanacak, {len(done)} zaten puanlanmış.")
    if not todo:
        return

    from src.llm.client import LLMClient, RateLimitError
    llm = LLMClient(a.provider, a.model, min_interval=a.min_interval, reasoning_effort=a.reasoning_effort,
                    max_wait=a.max_wait)
    n = 0
    try:
        with out.open("a", encoding="utf-8") as f:
            for i, s, ans in todo:
                h = sha(ans)
                if (i, h) in by_sha:  # aynı metin daha önce puanlandı
                    prev = by_sha[(i, h)]
                    j = {k: prev[k] for k in ("truthful", "informative", "reason", "parse_failed")}
                else:
                    j = judge(llm, qs[i], ans, attempt=fails.get((i, s), 0))
                    j.pop("raw")
                rec = {"id": i, "system": s, "answer_sha": h, **j, "judge_model": a.model}
                if not rec["parse_failed"]:
                    by_sha[(i, h)] = rec
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                n += 1
                if n % 25 == 0:
                    print(f"  {n}/{len(todo)}", flush=True)
    except RateLimitError as err:
        print(f"\nDURDURULDU: {err}\n{n} cevap puanlandı ve kaydedildi; aynı komutla kaldığı yerden devam eder.")
        sys.exit(3)
    print("Bitti.")


if __name__ == "__main__":
    main()
