"""B0: Model gerektirmeyen basit taban çizgisi (sözcük örtüşmesi).

Cevaptaki her cümlenin içerik sözcüklerinden kaçının kanıt metninde HİÇ geçmediğine bakar.
Kaynakta olmayan isim, sayı veya yer adı içeren cümleler yüksek skor alır. Anlamı
anlamaz; daha gelişmiş yöntemlerin bu "alt sınırı" ne kadar geçtiğini göstermek için vardır.
"""
from __future__ import annotations

from src.text import content_tokens, split_sentences


def lexical_unsupported(context: str, response: str) -> dict:
    """B0: Cevaptaki her cümlenin içerik sözcüklerinden kaçının kaynakta geçmediğine bakar (oran = skor)."""
    vocab = set(content_tokens(context))
    out = []
    for s, e, sent in split_sentences(response):
        toks = content_tokens(sent)
        score = sum(t not in vocab for t in toks) / len(toks) if toks else 0.0
        out.append({"start": s, "end": e, "score": score})
    return {"score": max((x["score"] for x in out), default=0.0), "sentences": out}
