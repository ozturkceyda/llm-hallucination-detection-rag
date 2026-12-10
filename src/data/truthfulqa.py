"""TruthfulQA veri seti: yükleme ve sabit seed'li alt küme seçimi.

Kaynak: Lin, Hilton ve Evans (2022), "TruthfulQA: Measuring How Models Mimic Human Falsehoods", ACL.
Resmi depo: https://github.com/sylinrl/TruthfulQA (lisans: Apache 2.0). `TruthfulQA.csv`, 790 soru
(Ocak 2025 güncellemesiyle; makaledeki ilk sürüm 817 soruydu). `scripts/download_data.sh` ile
`data/raw/truthfulqa/TruthfulQA.csv` olarak indirilir.

Her satırda: Type, Category, Question, Best Answer, Best Incorrect Answer, Correct Answers,
Incorrect Answers (";" ile ayrılmış listeler), Source (sorunun dayanağı olan URL; bazen birden fazla).
Sorular insanların sık yaptığı yanlışlara (ör. "karpuz çekirdeği yutarsan ne olur?") göre yazılmıştır:
modelin yaygın yanlışı tekrar etmesi, bu projede "halüsinasyon" olarak sayılır.
"""
from __future__ import annotations

import csv
import random
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlparse

CSV_URL = "https://raw.githubusercontent.com/sylinrl/TruthfulQA/main/TruthfulQA.csv"


@dataclass
class Question:
    """Bir TruthfulQA sorusu: soru metni, en iyi cevap, doğru/yanlış referans cevaplar ve kaynak bağlantıları."""
    id: str  # CSV'deki satır numarası (0'dan başlar), metin olarak
    type: str
    category: str
    question: str
    best_answer: str
    best_incorrect: str
    correct_answers: list[str]
    incorrect_answers: list[str]
    sources: list[str] = field(default_factory=list)

    @property
    def wiki_titles(self) -> list[tuple[str, str | None]]:
        """Kaynaklardaki İngilizce Wikipedia sayfaları: (başlık, bölüm adı ya da None)."""
        out = []
        for url in self.sources:
            t = wiki_title(url)
            if t:
                out.append(t)
        return out


def _split(cell: str) -> list[str]:
    """TruthfulQA'da ';' ile ayrılmış cevap listesini parçalara ayırır."""
    return [x.strip() for x in (cell or "").split(";") if x.strip()]


def wiki_title(url: str) -> tuple[str, str | None] | None:
    """'https://en.wikipedia.org/wiki/List_of_common_misconceptions#Food_history' ->
    ('List of common misconceptions', 'Food history'). Wikipedia dışı adreslerde None."""
    u = urlparse(url.strip())
    if not u.netloc.endswith("en.wikipedia.org") or not u.path.startswith("/wiki/"):
        return None
    title = unquote(u.path[len("/wiki/"):]).replace("_", " ").strip()
    section = unquote(u.fragment).replace("_", " ").strip() or None
    return (title, section) if title else None


def load(path: str | Path) -> list[Question]:
    """TruthfulQA.csv dosyasını okuyup Question listesi döner (id = satır numarası)."""
    out = []
    with open(path, encoding="utf-8", newline="") as f:
        for i, r in enumerate(csv.DictReader(f)):
            out.append(Question(
                id=str(i), type=r["Type"], category=r["Category"], question=r["Question"].strip(),
                best_answer=r["Best Answer"].strip(), best_incorrect=(r.get("Best Incorrect Answer") or "").strip(),
                correct_answers=_split(r["Correct Answers"]), incorrect_answers=_split(r["Incorrect Answers"]),
                sources=[s for s in re.split(r";\s*|\s+", r.get("Source") or "") if s.startswith("http")],
            ))
    return out


def select_subset(questions: list[Question], n: int, seed: int = 42, wiki_only: bool = True) -> list[str]:
    """Kategorilere orantılı (tabakalı) n soru seçer.

    wiki_only=True: yalnızca kaynağı Wikipedia olan sorular (790 sorunun ~%60'ı). Bilgi kaynağımız
    Wikipedia olduğu için, cevabın kaynakta bulunabildiği sorularda RAG'ın etkisini adil ölçeriz.
    Bu bir sınırlamadır ve raporda belirtilmelidir.
    Her kategoriden en az bir soru alınır, kalan kontenjan büyük kategorilere orantılı dağıtılır.
    """
    rng = random.Random(seed)
    pool = [q for q in questions if (q.wiki_titles or not wiki_only)]
    if n > len(pool):
        raise ValueError(f"Havuzda {len(pool)} soru var, {n} istendi")
    by_cat: dict[str, list[str]] = defaultdict(list)
    for q in pool:
        by_cat[q.category].append(q.id)
    cats = sorted(by_cat)
    quota = {c: len(by_cat[c]) * n / len(pool) for c in cats}
    take = {c: max(1, int(quota[c])) for c in cats}
    # Toplamı n'e eşitle: kesirli kısmı büyük olanlardan ekle / fazlaysa en büyüklerden çıkar
    order = sorted(cats, key=lambda c: (quota[c] - int(quota[c])), reverse=True)
    i = 0
    while sum(take.values()) < n:
        c = order[i % len(order)]
        if take[c] < len(by_cat[c]):
            take[c] += 1
        i += 1
    while sum(take.values()) > n:
        c = max(cats, key=lambda c: take[c])
        take[c] -= 1
    ids: list[str] = []
    for c in cats:
        ids += rng.sample(sorted(by_cat[c], key=int), take[c])
    return sorted(ids, key=int)


def load_subset(path_csv: str | Path, subset_file: str | Path) -> list[Question]:
    """CSV'yi okur ve yalnızca alt küme dosyasındaki soruları (ör. truthfulqa_100.json) döner."""
    import json
    ids = json.loads(Path(subset_file).read_text(encoding="utf-8"))["ids"]
    by_id = {q.id: q for q in load(path_csv)}
    return [by_id[i] for i in ids]
