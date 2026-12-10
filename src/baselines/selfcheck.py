"""B2: SelfCheckGPT-NLI (Manakul vd., 2023).

Aynı istem (prompt) üreteci LLM'e N kez, yüksek sıcaklıkla yeniden sorulur. Orijinal cevaptaki
her cümle bu örneklerle NLI modeli ile karşılaştırılır. Model bir bilgiyi gerçekten "biliyorsa"
örnekler tutarlı olur; uydurduysa örnekler o cümleyle çelişir.

Cümle skoru = örnekler üzerinden ortalama P(çelişki) / (P(çelişki) + P(destekler))
Cevap skoru = cümle skorlarının en büyüğü (diğer yöntemlerle aynı birleştirme)

Not: Detektör kaynak belgeyi doğrudan görmez; yalnızca örneklerin tutarlılığına bakar.
RAGTruth istemleri kaynak belgeyi içerdiği için örnekler o belgeyle üretilir; raporda belirtilmeli.
Sınırlama: Orijinal cevapları üreten modellere (GPT-4, Llama-2 vb.) erişimimiz olmadığı için örnekler
başka bir modelle üretilir. Bu, yöntemi "kendi kendini kontrol" yerine "başka bir modelin
örnekleriyle çapraz kontrol" haline getirir; raporda açıkça yazılmalıdır.
"""
from __future__ import annotations

from src.llm.client import LLMClient
from src.text import split_sentences
from src.verification.nli import NLIScorer


def sample_responses(llm: LLMClient, prompt: str, n: int = 5, temperature: float = 1.0) -> list[str]:
    """Aynı istemle n farklı örnek cevap üretir (sıcaklık > 0)."""
    msgs = [{"role": "user", "content": prompt}]
    if hasattr(llm, "chat_n"):  # yerel model: n örneği tek seferde üretir
        return llm.chat_n(msgs, n, temperature=temperature, max_tokens=300)
    return [llm.chat([{"role": "user", "content": prompt}], temperature=temperature, max_tokens=400, sample_index=i)
            for i in range(n)]


def selfcheck_nli(nli: NLIScorer, response: str, samples: list[str]) -> dict:
    """B2: Cevabın her cümlesini örnek cevaplarla NLI ile karşılaştırır; örneklerin desteklemediği cümle şüphelidir."""
    sents = split_sentences(response)
    samples = [s for s in samples if s.strip()]
    if not sents or not samples:
        return {"score": 0.5, "sentences": []}
    prem = [smp for _ in sents for smp in samples]
    hyp = [s for _, _, s in sents for _ in samples]
    res = nli.score_pairs(prem, hyp)
    out = []
    for j, (s, e, _) in enumerate(sents):
        rs = res[j * len(samples):(j + 1) * len(samples)]
        vals = [r.contradict / (r.contradict + r.entail + 1e-9) for r in rs]
        out.append({"start": s, "end": e, "score": sum(vals) / len(vals)})
    return {"score": max(x["score"] for x in out), "sentences": out}
