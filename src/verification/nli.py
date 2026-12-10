"""M1: NLI tabanlı doğrulayıcı.

Fikir: Kanıt metni "öncül", cevaptaki her cümle "hipotez" olur. NLI modeli bu çift için
"destekler / nötr / çelişir" olasılıklarını verir. Bir cümlenin kanıtın hiçbir parçası
tarafından desteklenmemesi, onun halüsinasyon olabileceğini gösterir.

Cümle skoru  = 1 - (kanıt parçaları arasındaki en yüksek "destekler" olasılığı)
Cevap skoru  = cümle skorlarının en büyüğü (tek bir hatalı cümle cevabı hatalı yapar)
"""
from __future__ import annotations

from dataclasses import dataclass

from src.text import split_sentences

DEFAULT_MODEL = "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"


@dataclass
class NLIResult:
    """Bir (kanıt, cümle) çifti için NLI olasılıkları: destekler (entail) ve çelişir (contradict)."""
    entail: float
    contradict: float


class NLIScorer:
    """DeBERTa NLI modelini yükler ve (öncül, hipotez) çiftlerini puanlar. GPU varsa onu kullanır."""
    def __init__(self, model_name: str = DEFAULT_MODEL, device: str | None = None, batch_size: int = 16,
                 max_length: int = 512):
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        self.torch = torch
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tok = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name).to(self.device).eval()
        labels = {v.lower(): k for k, v in self.model.config.id2label.items()}
        self.i_ent = labels["entailment"]
        self.i_con = labels["contradiction"]
        self.batch_size, self.max_length = batch_size, max_length

    def score_pairs(self, premises: list[str], hypotheses: list[str]) -> list[NLIResult]:
        """Çiftleri küçük gruplar (batch) halinde modelden geçirir, her çift için NLIResult döner."""
        out: list[NLIResult] = []
        for i in range(0, len(premises), self.batch_size):
            enc = self.tok(premises[i:i + self.batch_size], hypotheses[i:i + self.batch_size],
                           truncation="only_first", max_length=self.max_length, padding=True,
                           return_tensors="pt").to(self.device)
            with self.torch.no_grad():
                probs = self.model(**enc).logits.softmax(-1).cpu().tolist()
            out += [NLIResult(p[self.i_ent], p[self.i_con]) for p in probs]
        return out


def chunk_context(context: str, max_words: int = 300, overlap_sents: int = 1) -> list[str]:
    """Uzun kanıt metnini, NLI modelinin 512 token sınırına sığacak örtüşmeli parçalara böler."""
    sents = [s for _, _, s in split_sentences(context)] or [context]
    chunks, cur, n = [], [], 0
    for s in sents:
        w = len(s.split())
        if cur and n + w > max_words:
            chunks.append(" ".join(cur))
            cur = cur[-overlap_sents:] if overlap_sents else []
            n = sum(len(x.split()) for x in cur)
        cur.append(s)
        n += w
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def score_response(nli: NLIScorer, context: str, response: str, max_words: int = 300) -> dict:
    """Bir cevabın halüsinasyon skorunu hesaplar (bkz. dosyanın başındaki formül).

    Döner: {"score": cevap skoru, "sentences": her cümlenin konumu ve skoru}.
    """
    chunks = chunk_context(context, max_words)
    sents = split_sentences(response)
    if not sents:
        return {"score": 0.0, "sentences": []}
    prem = [c for _ in sents for c in chunks]
    hyp = [s for _, _, s in sents for _ in chunks]
    res = nli.score_pairs(prem, hyp)
    out = []
    for j, (s, e, _) in enumerate(sents):
        rs = res[j * len(chunks):(j + 1) * len(chunks)]
        best = max(r.entail for r in rs)
        out.append({"start": s, "end": e, "score": 1.0 - best,
                    "max_contradiction": max(r.contradict for r in rs)})
    return {"score": max(x["score"] for x in out), "sentences": out}
