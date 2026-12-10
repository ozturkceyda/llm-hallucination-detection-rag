"""Metin yardımcıları: karakter konumlarını koruyan cümle bölme ve basit sözcük ayırma."""
from __future__ import annotations

import re

_SENT_END = re.compile(r"(?<=[.!?])[\"')\]]?\s+(?=[\"'(\[]?[A-Z0-9])|\n+")
_TOKEN = re.compile(r"[A-Za-z0-9]+(?:[.,:'][A-Za-z0-9]+)*")

STOPWORDS = frozenset(
    """a an the and or but if then than so of in on at to for from by with without about as into
    over under after before is are was were be been being it its this that these those there here
    he she they them his her their we our you your i me my not no do does did done have has had
    can could will would should may might must also very more most such which who whom whose what
    when where why how all any both each few other some own same just only up down out off again""".split()
)


def split_sentences(text: str) -> list[tuple[int, int, str]]:
    """Metni cümlelere böler; her cümle için (başlangıç, bitiş, metin) döner.

    Konumlar orijinal metne göredir, böylece cümle düzeyindeki tahminler RAGTruth'un
    karakter düzeyindeki etiketleriyle karşılaştırılabilir.
    """
    out: list[tuple[int, int, str]] = []
    start = 0
    for m in _SENT_END.finditer(text):
        _append(out, text, start, m.start())
        start = m.end()
    _append(out, text, start, len(text))
    return out


def _append(out: list, text: str, s: int, e: int) -> None:
    """Boş olmayan cümleyi baştaki/sondaki boşlukları atarak (konumları koruyarak) listeye ekler."""
    while s < e and text[s].isspace():
        s += 1
    while e > s and text[e - 1].isspace():
        e -= 1
    if e > s:
        out.append((s, e, text[s:e]))


def content_tokens(text: str) -> list[str]:
    """Küçük harfe çevrilmiş, durak sözcükleri ayıklanmış içerik sözcükleri."""
    toks = (t.lower() for t in _TOKEN.findall(text))
    return [t for t in toks if (len(t) > 2 or t.isdigit()) and t not in STOPWORDS]
