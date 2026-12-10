"""Tespit yöntemlerini RAGTruth test alt kümesinde değerlendirir.

Eşik, her yöntem için geliştirme (dev) kümesinde F1'i en yükselten değer olarak seçilir ve
test'e o haliyle uygulanır. Dev tahmini yoksa 0,5 kullanılır (raporda belirtilir).

Kullanım:
  python scripts/evaluate.py --methods b0_lexical m1_nli b1_self_eval
  python scripts/evaluate.py --methods b0_lexical m1_nli b1_self_eval b2_selfcheck --tag _small \
      --test experiments/subsets/ragtruth_test_small.json --dev experiments/subsets/ragtruth_dev_small.json
Çıktılar: experiments/results/summary.csv ve summary.md
"""
import argparse
import csv
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import ragtruth  # noqa: E402
from src.evaluation import metrics as M  # noqa: E402

RES = ROOT / "experiments" / "results"


def read_preds(method: str) -> dict:
    """Bir yöntemin tüm sonuç dosyalarını birleştirir (ör. küçük alt küme tam kümenin parçasıdır)."""
    out = {}
    for path in sorted(RES.glob(f"{method}__*.jsonl")):
        for line in path.open(encoding="utf-8"):
            r = json.loads(line)
            out[r["id"]] = r
    return out


def main() -> None:
    """Yöntemlerin tahminlerini okur, eşiği dev kümesinde seçer, test metriklerini tabloya yazar."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--methods", nargs="+", required=True)
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--test", default=str(ROOT / "experiments/subsets/ragtruth_test.json"))
    ap.add_argument("--dev", default=str(ROOT / "experiments/subsets/ragtruth_dev.json"))
    ap.add_argument("--bootstrap", type=int, default=1000)
    ap.add_argument("--tag", default="", help="çıktı dosyası soneki, ör. _small")
    a = ap.parse_args()

    test = ragtruth.load_subset(a.raw, a.test)
    dev = ragtruth.load_subset(a.raw, a.dev)
    y = np.array([e.label for e in test])
    pos_rate = y.mean()
    rows, preds_bin = [], {}
    for m in a.methods:
        pt = pd_ = read_preds(m)
        missing = [e.id for e in test if e.id not in pt]
        if missing:
            print(f"UYARI: {m} için {len(missing)} test tahmini eksik, atlanıyor.")
            continue
        dev_ok = all(e.id in pd_ for e in dev)
        thr = M.best_threshold([e.label for e in dev], [pd_[e.id]["score"] for e in dev]) if dev_ok else 0.5
        s = np.array([pt[e.id]["score"] for e in test])
        p = (s >= thr).astype(int)
        preds_bin[m] = p
        row = {"method": m, "threshold": round(thr, 4), "threshold_from": "dev" if dev_ok else "0.5 (dev yok)"}
        row |= M.binary_metrics(y, p) | M.ranking_metrics(y, s)
        row["ece"] = M.ece(y, s)
        lo, hi = M.bootstrap_ci(lambda yy, pp: M.binary_metrics(yy, pp)["f1"], y, p, a.bootstrap)
        row["f1_ci"] = f"[{lo:.3f}, {hi:.3f}]"
        lo, hi = M.bootstrap_ci(lambda yy, ss: M.ranking_metrics(yy, ss)["auroc"], y, s, a.bootstrap)
        row["auroc_ci"] = f"[{lo:.3f}, {hi:.3f}]"
        # Aralık (span) tahmini veren yöntemler: B0, M1 (cümle skorları), M3 doğrulayıcı (işaretlenen aralıklar).
        # Doğrulayıcı temiz bulduğu cevaplarda boş liste döner; bu da geçerli bir tahmindir.
        if all("sentences" in pt[e.id] for e in test) and any(pt[e.id]["sentences"] for e in test):
            gold = [[(st, en) for st, en, _ in e.spans] for e in test]
            pred = [[(x["start"], x["end"]) for x in pt[e.id].get("sentences", []) if x["score"] >= thr] for e in test]
            row |= M.span_f1(gold, pred)
        for task in ragtruth.TASKS:
            idx = np.array([e.task == task for e in test])
            row[f"f1_{task}"] = M.binary_metrics(y[idx], p[idx])["f1"]
            row[f"auroc_{task}"] = M.ranking_metrics(y[idx], s[idx])["auroc"]
        rows.append(row)

    ref_f1 = 2 * pos_rate / (1 + pos_rate)
    print(f"\nTest: {len(test)} cevap, halüsinasyon oranı %{100 * pos_rate:.1f}. "
          f"Her şeye 'halüsinasyon' diyen yöntemin F1'i: {ref_f1:.3f}; AUPRC'nin rastgele değeri: {pos_rate:.3f}\n")
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with (RES / f"summary{a.tag}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    cols = ["method", "threshold_from", "precision", "recall", "f1", "f1_ci", "auroc", "auroc_ci", "auprc", "ece", "span_f1"]
    fmt = lambda v: f"{v:.3f}" if isinstance(v, float) else str(v)  # noqa: E731
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(fmt(r.get(c, "-")) for c in cols) + " |" for r in rows]
    lines += ["", f"Test: {len(test)} cevap, halüsinasyon oranı %{100 * pos_rate:.1f}. "
                  f"Referans: her şeye 'halüsinasyon' diyen yöntemin F1'i {ref_f1:.3f}; AUPRC'nin rastgele değeri {pos_rate:.3f}."]
    if len(preds_bin) > 1:
        lines += ["", "McNemar (aynı örneklerde doğru/yanlış farkı):", ""]
        for x, z in itertools.combinations(preds_bin, 2):
            t = M.mcnemar(y, preds_bin[x], preds_bin[z])
            lines.append(f"- {x} vs {z}: yalnız {x} doğru {t['a_only_correct']}, yalnız {z} doğru "
                         f"{t['b_only_correct']}, p = {t['p_value']:.4f}")
    (RES / f"summary{a.tag}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
