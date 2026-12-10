"""RAGTruth veri seti: yükleme, bağlam metni oluşturma ve sabit seed'li alt küme seçimi.

Veri: https://github.com/ParticleMedia/RAGTruth (MIT). `scripts/download_data.sh` ile
`data/raw/ragtruth/` altına indirilir.
"""
from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from pathlib import Path

TASKS = ("QA", "Summary", "Data2txt")


@dataclass
class Example:
    """Bir RAGTruth örneği: görev türü, kaynak metin (context), modelin cevabı ve insan etiketli halüsinasyon aralıkları."""
    id: str
    source_id: str
    task: str
    model: str
    split: str
    quality: str
    response: str
    prompt: str
    context: str
    question: str | None
    spans: list[tuple[int, int, str]] = field(default_factory=list)  # (start, end, label_type)

    @property
    def label(self) -> int:
        """Cevap düzeyinde etiket: en az bir halüsinasyon aralığı varsa 1."""
        return int(bool(self.spans))


def _flatten(obj, prefix: str = "") -> list[str]:
    """Data2txt'teki iç içe JSON'u NLI modelinin okuyabileceği 'anahtar: değer' satırlarına çevirir."""
    lines: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            lines += _flatten(v, f"{prefix}{k} ")
    elif isinstance(obj, list):
        for i, v in enumerate(obj, 1):
            lines += _flatten(v, f"{prefix}{i} ")
    elif obj not in (None, "", "None"):
        lines.append(f"{prefix.strip()}: {obj}")
    return lines


def build_context(task: str, source_info) -> tuple[str, str | None]:
    """Görev türüne göre kanıt metnini ve (varsa) soruyu döner."""
    if task == "QA":
        return source_info["passages"], source_info["question"]
    if task == "Summary":
        return source_info, None
    if task == "Data2txt":
        return "\n".join(_flatten(source_info)), None
    raise ValueError(f"Bilinmeyen görev türü: {task}")


def load(raw_dir: str | Path) -> list[Example]:
    """RAGTruth'un ham dosyalarını (data/raw/ragtruth) okuyup Example listesi döner."""
    d = Path(raw_dir) / "ragtruth" / "dataset"
    sources = {}
    with open(d / "source_info.jsonl", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            sources[r["source_id"]] = r
    out = []
    with open(d / "response.jsonl", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            s = sources[r["source_id"]]
            context, question = build_context(s["task_type"], s["source_info"])
            out.append(
                Example(
                    id=r["id"],
                    source_id=r["source_id"],
                    task=s["task_type"],
                    model=r["model"],
                    split=r["split"],
                    quality=r["quality"],
                    response=r["response"],
                    prompt=s["prompt"],
                    context=context,
                    question=question,
                    spans=[(lab["start"], lab["end"], lab["label_type"]) for lab in r["labels"]],
                )
            )
    return out


def select_subset(examples: list[Example], split: str, n_per_task: int, seed: int = 42) -> list[str]:
    """Görev türü başına n örnek seçer (yalnızca quality == 'good').

    Halüsinasyon oranı doğal haliyle bırakılır; dengeleme yapılmaz, böylece sonuçlar
    gerçek dağılımı yansıtır. Aynı seed her zaman aynı kimlikleri verir.
    """
    rng = random.Random(seed)
    ids: list[str] = []
    for task in TASKS:
        pool = sorted(
            (e.id for e in examples if e.split == split and e.task == task and e.quality == "good"),
            key=int,
        )
        if len(pool) < n_per_task:
            raise ValueError(f"{task}/{split} için yeterli örnek yok: {len(pool)} < {n_per_task}")
        ids += rng.sample(pool, n_per_task)
    return sorted(ids, key=int)


def load_subset(raw_dir: str | Path, subset_file: str | Path) -> list[Example]:
    """Ham veriyi okur ve yalnızca alt küme dosyasındaki (experiments/subsets/*.json) örnekleri döner."""
    ids = json.loads(Path(subset_file).read_text(encoding="utf-8"))["ids"]
    by_id = {e.id: e for e in load(raw_dir)}
    return [by_id[i] for i in ids]
