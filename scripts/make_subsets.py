"""Deneylerde kullanılacak sabit alt kümeleri oluşturur ve experiments/subsets/ altına yazar.

- ragtruth_test.json : test kümesinden görev başına 200 cevap (600) -> Deney 1 raporlanan sonuçlar
- ragtruth_dev.json  : train kümesinden görev başına 100 cevap (300) -> eşik seçimi (test'e dokunmadan)
- halueval_qa.json   : 300 soru -> Deney 2

Kullanım: python scripts/make_subsets.py --raw data/raw
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import halueval, ragtruth  # noqa: E402


def write(path: Path, ids: list[str], meta: dict) -> None:
    path.write_text(json.dumps({**meta, "n": len(ids), "ids": ids}, indent=1) + "\n", encoding="utf-8")
    print(f"{path.relative_to(ROOT)}: {len(ids)} örnek")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    out = ROOT / "experiments" / "subsets"
    out.mkdir(parents=True, exist_ok=True)
    rt = ragtruth.load(a.raw)
    write(out / "ragtruth_test.json", ragtruth.select_subset(rt, "test", 200, a.seed),
          {"dataset": "RAGTruth", "split": "test", "per_task": 200, "seed": a.seed})
    write(out / "ragtruth_dev.json", ragtruth.select_subset(rt, "train", 100, a.seed),
          {"dataset": "RAGTruth", "split": "train", "per_task": 100, "seed": a.seed})
    he = halueval.load(a.raw)
    write(out / "halueval_qa.json", halueval.select_subset(he, 300, a.seed),
          {"dataset": "HaluEval-QA", "n_requested": 300, "seed": a.seed})


if __name__ == "__main__":
    main()
