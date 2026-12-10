"""Bir tespit yöntemini RAGTruth alt kümesi üzerinde çalıştırır, tahminleri JSONL olarak yazar.

Yöntemler:
  b0_lexical   Sözcük örtüşmesi (model gerektirmez)
  b1_self_eval LLM öz-değerlendirme, kanıtsız (API anahtarı gerekir)
  b2_selfcheck SelfCheckGPT-NLI (API anahtarı + NLI modeli gerekir)
  m1_nli       NLI doğrulayıcı, kanıtlı (NLI modeli gerekir, GPU önerilir)
  m3_verifier  M3'ün Verification Agent'ı tek başına, kanıtlı (API anahtarı gerekir)

Örnek:
  python scripts/run_baseline.py --method m1_nli --subset experiments/subsets/ragtruth_test.json
  python scripts/run_baseline.py --method b1_self_eval --provider groq --model qwen/qwen3.8-27b --reasoning-effort none --subset ...

Çıktı satırı: {"id", "score", "sentences": [{"start","end","score"}, ...]}
Yarıda kalırsa aynı komutla yeniden çalıştırın; tamamlanan örnekler atlanır.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import ragtruth  # noqa: E402


def main() -> None:
    """Komut satırı ayarlarını okur, daha önce yapılmış örnekleri atlar, kalanları _run ile çalıştırır.

    Kota dolarsa o ana kadarki sonuçlar korunur ve çıkış kodu 3 ile durur.
    """
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True, choices=["b0_lexical", "b1_self_eval", "b2_selfcheck", "m1_nli",
                                                            "m3_verifier"])
    ap.add_argument("--subset", required=True)
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--out", default=None)
    ap.add_argument("--provider", default="groq", choices=["groq", "gemini", "local"])
    ap.add_argument("--model", default=None, help="LLM modeli (B1, B2). Sağlayıcının konsolundan güncel adı kontrol edin.")
    ap.add_argument("--nli-model", default=None)
    ap.add_argument("--samples", type=int, default=5, help="B2 için örnek sayısı")
    ap.add_argument("--min-interval", type=float, default=2.0, help="LLM çağrıları arası en az saniye (oran sınırı)")
    ap.add_argument("--max-wait", type=float, default=90.0,
                    help="Bir 429 için en fazla kaç saniye beklensin; API daha uzun isterse betik durur")
    ap.add_argument("--reasoning-effort", default=None,
                    help="Akıl yürüten modeller için: qwen'de 'none', gpt-oss'ta 'low' önerilir")
    ap.add_argument("--limit", type=int, default=None, help="yalnızca alt kümenin ilk N örneği (deneme için)")
    a = ap.parse_args()

    subset_name = Path(a.subset).stem
    out = Path(a.out or ROOT / "experiments" / "results" / f"{a.method}__{subset_name}.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        done = {json.loads(l)["id"] for l in out.open(encoding="utf-8")}
    examples = [e for e in ragtruth.load_subset(a.raw, a.subset)[: a.limit] if e.id not in done]
    print(f"{a.method}: {len(examples)} örnek kaldı ({len(done)} tamamlanmış) -> {out}")
    if not examples:
        print("Hepsi zaten tamamlanmış, atlanıyor.")
        return

    llm = nli = None
    if a.method in ("b1_self_eval", "b2_selfcheck", "m3_verifier"):
        if not a.model:
            sys.exit("--model gerekli (ör. Groq için qwen/qwen3.8-27b, yerel için Qwen/Qwen2.5-3B-Instruct)")
        if a.provider == "local":
            from src.llm.local import LocalLLMClient
            llm = LocalLLMClient(a.model)
        else:
            from src.llm.client import LLMClient
            llm = LLMClient(a.provider, a.model, min_interval=a.min_interval, reasoning_effort=a.reasoning_effort,
                            max_wait=a.max_wait)
    if a.method in ("b2_selfcheck", "m1_nli"):
        from src.verification.nli import DEFAULT_MODEL, NLIScorer
        nli = NLIScorer(a.nli_model or DEFAULT_MODEL)

    try:
        _run(a, examples, out, llm, nli)
    except Exception as err:
        if type(err).__name__ != "RateLimitError":
            raise
        saved = sum(1 for _ in out.open(encoding="utf-8"))
        print(f"\nDURDURULDU: {err}")
        print(f"Kaydedilen: {saved}/{len(done) + len(examples)} örnek -> {out}")
        if err.daily:
            print("Günlük kota dolu: API'nin önerdiği süre dolmadan yeniden denemek işe yaramaz. Sonra aynı komutu yeniden çalıştırın.")
        else:
            print("Birkaç dakika bekleyip aynı komutu yeniden çalıştırın.")
        print("Tamamlanan örnekler atlanır. Colab oturumu kapanacaksa önce sonuçları yedekleyin (notebook'taki yedek hücresi).")
        sys.exit(3)
    print("Bitti.")


def _run(a, examples, out, llm, nli) -> None:
    """Kalan örnekleri tek tek işler ve her sonucu hemen dosyaya ekler (Colab koparsa kayıp olmaz)."""
    with out.open("a", encoding="utf-8") as f:
        for i, e in enumerate(examples, 1):
            if a.method == "b0_lexical":
                from src.baselines.simple import lexical_unsupported
                r = lexical_unsupported(e.context, e.response)
            elif a.method == "m1_nli":
                from src.verification.nli import score_response
                r = score_response(nli, e.context, e.response)
            elif a.method == "m3_verifier":
                from src.agent.verifier import verify_ragtruth
                r = verify_ragtruth(llm, e.task, e.question, e.context, e.response)
            elif a.method == "b1_self_eval":
                from src.baselines.self_eval import self_eval
                r = self_eval(llm, e.task, e.question, e.response)
            else:
                from src.baselines.selfcheck import sample_responses, selfcheck_nli
                r = selfcheck_nli(nli, e.response, sample_responses(llm, e.prompt, a.samples))
            f.write(json.dumps({"id": e.id, **r}, ensure_ascii=False) + "\n")
            f.flush()
            if i % 25 == 0:
                print(f"  {i}/{len(examples)}", flush=True)


if __name__ == "__main__":
    main()
