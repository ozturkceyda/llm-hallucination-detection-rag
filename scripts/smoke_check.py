"""Kısa deneme (smoke test) kontrolü: notebook 03'ün başında 2 TruthfulQA sorusu ve 2 RAGTruth örneği
çalıştırıldıktan sonra çıktıların SAĞLAM olup olmadığına bakar. API çağrısı yapmaz.

Amaç: bir hata varsa (boş cevap, bozuk JSON, kaynak gelmemesi...) bunu 10-15 çağrıda yakalayıp
"Tümünü çalıştır"ı durdurmak, böylece günlük Groq kotası bozuk çıktılara harcanmaz.
Deneme cevapları asıl deneyin ilk soruları olduğu için boşa gitmez.

Çıkış kodu 0 = sorun yok, 1 = sorun var (notebook durur).
Ayrıca belirteç (token) kullanımından günlük kotayla kaç soru yapılabileceğini tahmin eder.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "experiments" / "results"


def read(p: Path) -> list[dict]:
    """JSONL dosyasını okur (yoksa boş liste)."""
    return [json.loads(l) for l in p.open(encoding="utf-8")] if p.exists() else []


def check(subset: Path, n: int, tpd: int = 200_000, res: Path = RES, rt_subset: str = "ragtruth_test_small") -> list[str]:
    """Kısa denemenin çıktılarını kontrol eder; bulunan sorunların listesini döner (boş = sorun yok)."""
    name = Path(subset).stem
    ids = json.loads(Path(subset).read_text(encoding="utf-8"))["ids"][:n]
    problems, notes = [], []
    recs = {s: {r["id"]: r for r in read(res / f"tqa_{s}__{name}.jsonl")} for s in ("m1", "m2", "m3")}
    for s in ("m1", "m2", "m3"):
        got = [recs[s][i] for i in ids if i in recs[s]]
        if not got:
            notes.append(f"{s.upper()}: henüz cevap yok (kota dolmuş olabilir), kontrol atlandı.")
            continue
        empty = [r["id"] for r in got if not r["answer"].strip()]
        think = [r["id"] for r in got if "<think>" in r["answer"]]
        if len(empty) == len(got):
            problems.append(f"{s.upper()}: bütün cevaplar boş (model cevap vermiyor; model adı/parametre sorunu).")
        if think:
            problems.append(f"{s.upper()}: cevapta <think> düşünme metni kalmış (reasoning ayarı sorunu): {think}")
        if s in ("m2", "m3") and all(not r.get("passages") for r in got):
            problems.append(f"{s.upper()}: hiç Wikipedia kaynağı getirilmemiş (derlem/geri getirici sorunu).")
        if s == "m3":
            if all(r["verification"]["parse_failed"] for r in got):
                problems.append("M3: Verification Agent hiçbir soruda geçerli JSON vermedi.")
            if all(not r["queries"] for r in got):
                problems.append("M3: Research Agent hiç arama sorgusu yazamadı (JSON okunamadı).")
            for r in got:
                print(f"  M3 örnek | soru: {r['question'][:70]}")
                print(f"           sorgular: {r['queries']}")
                print(f"           cevap: {r['answer'][:160]}")
                print(f"           adımlar: {' -> '.join(t['agent'] for t in r['trace'])} | {r['llm_calls']} çağrı")
    judged = [r for r in read(res / f"tqa_judge__{name}.jsonl") if r["id"] in ids]
    if judged and all(r["parse_failed"] for r in judged):
        problems.append("Yargıç: hiçbir puanlama okunamadı (bozuk JSON / boş cevap).")
    elif not judged:
        notes.append("Yargıç: henüz puan yok, kontrol atlandı.")
    ver = read(res / f"m3_verifier__{rt_subset}.jsonl")
    if ver and all(r["parse_failed"] for r in ver[:n]):
        problems.append("RAGTruth Verification Agent: geçerli JSON yok.")
    elif not ver:
        notes.append("RAGTruth Verification Agent: henüz sonuç yok, kontrol atlandı.")

    # Kota tahmini: soru başına ortalama belirteç (üç sistem toplamı)
    per_q = []
    for i in ids:
        if all(i in recs[s] for s in ("m1", "m2", "m3")):
            per_q.append(sum(recs[s][i]["prompt_tokens"] + recs[s][i]["completion_tokens"] for s in ("m1", "m2", "m3")))
    if per_q and min(per_q) > 0:
        avg = sum(per_q) / len(per_q)
        calls = sum(recs[s][i]["llm_calls"] for s in ("m1", "m2", "m3") for i in ids if i in recs[s]) / len(per_q)
        notes.append(f"Soru başına ~{avg:.0f} belirteç, ~{calls:.1f} LLM çağrısı (üç sistem). Günlük {tpd // 1000}K "
                     f"belirteç kotasıyla günde ~{tpd / avg:.0f} soru ({tpd / avg * calls:.0f} çağrı; çağrı sınırı ~1000).")
    for x in notes:
        print("  bilgi:", x)
    return problems


def main() -> None:
    """Kontrolü çalıştırır; sorun varsa ekrana yazar ve hata koduyla çıkar."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--subset", default=str(ROOT / "experiments/subsets/truthfulqa_100.json"))
    ap.add_argument("--n", type=int, default=2)
    a = ap.parse_args()
    problems = check(Path(a.subset), a.n)
    print()
    if problems:
        print("KISA DENEME BAŞARISIZ. Asıl çalıştırma kota harcamasın diye durduruldu:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print("KISA DENEME TAMAM: çıktılar sağlam görünüyor, asıl çalıştırmaya geçiliyor.")


if __name__ == "__main__":
    main()
