"""HaluEval-QA: yükleme ve Deney 2 için alt küme seçimi.

Not: Hazır `hallucinated_answer` alanı tespit deneyinde kullanılmaz. Bu cevaplar doğru
cevaplardan belirgin biçimde uzun olduğu için yalnızca uzunluğa bakan bir kural ~%94,5
doğruluk alır (bkz. scripts/halueval_length_baseline.py). Deney 2'de yalnızca soru,
doğru cevap ve bilgi pasajı kullanılır.
"""
from __future__ import annotations

import json
import random
from pathlib import Path


def load(raw_dir: str | Path) -> list[dict]:
    """HaluEval-QA ham dosyasını okur (artık deneylerde kullanılmıyor, Aşama 1 analizi için duruyor)."""
    path = Path(raw_dir) / "halueval" / "qa_data.json"
    with open(path, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    return [
        {"id": str(i), "question": r["question"], "answer": r["right_answer"], "knowledge": r["knowledge"]}
        for i, r in enumerate(rows)
    ]


def select_subset(rows: list[dict], n: int, seed: int = 42) -> list[str]:
    """Sabit seed ile n soruluk alt küme seçer (artık kullanılmıyor)."""
    rng = random.Random(seed)
    return sorted(rng.sample([r["id"] for r in rows], n), key=int)
