"""Verification Agent: cevabı iddialara (claims) böler ve her iddiayı kaynaklarla karşılaştırır.

Aynı fonksiyon iki yerde kullanılır:
  - M3'ün içinde (TruthfulQA): taslak cevabı geri getirilen Wikipedia parçalarıyla karşılaştırır.
  - Tek başına bir tespit yöntemi olarak (RAGTruth): RAGTruth'taki cevabı, o cevabın kaynak belgesiyle
    karşılaştırır. Böylece Verification Agent'ın tespit başarısı B0, B1, B2 ve NLI ile aynı test
    kümesinde, aynı metriklerle (P, R, F1, AUROC, span F1) ölçülebilir.

Her iddia üç etiketten birini alır: supported / contradicted / not_enough_info.
"contradicted" ya da "not_enough_info" olan en az bir iddia varsa cevap "halüsinasyonlu" sayılır
(RAGTruth'un tanımı da kaynakta dayanağı olmayan bilgiyi halüsinasyon sayar).
"""
from __future__ import annotations

import json
import re

from src.agent import prompts as P

VERDICTS = ("supported", "contradicted", "not_enough_info")
_THINK = re.compile(r"<think>.*?</think>", re.S)


def clean(text: str) -> str:
    """Akıl yürüten modellerin <think> bloklarını ve kod çitlerini temizler."""
    text = _THINK.sub("", text or "")
    if "<think>" in text:  # belirteç sınırında kesilmiş, kapanmamış düşünme bloğu: geri kalanı at
        text = text.split("<think>")[0]
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    return text.strip()


def parse_json(text: str) -> dict | None:
    """Model çıktısından ilk geçerli JSON nesnesini çıkarır; bulamazsa None."""
    text = clean(text)
    start = text.find("{")
    while start != -1:
        depth = 0
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        obj = json.loads(text[start:i + 1])
                        if isinstance(obj, dict):
                            return obj
                    except json.JSONDecodeError:
                        break
        start = text.find("{", start + 1)
    return None


def _norm_verdict(v) -> str:
    """Modelin yazdığı etiketi (ör. "Supported", "refuted") üç standart etiketten birine çevirir."""
    v = str(v or "").lower().replace(" ", "_").replace("-", "_")
    if v.startswith("support"):
        return "supported"
    if v.startswith("contra") or v in ("refuted", "false"):
        return "contradicted"
    return "not_enough_info"


def parse_verification(raw: str) -> dict:
    """Verification Agent'ın JSON çıktısını okur: iddialar, etiketleri, kanıt numaraları ve olasılık.

    JSON okunamazsa parse_failed=True döner (karar verilmez).
    """
    obj = parse_json(raw)
    if obj is None:
        return {"claims": [], "probability": None, "missing_info": "", "parse_failed": True}
    claims = []
    for c in obj.get("claims") or []:
        if not isinstance(c, dict):
            continue
        ev = c.get("evidence") or []
        claims.append({"claim": str(c.get("claim", "")), "span": str(c.get("span", "") or ""),
                       "verdict": _norm_verdict(c.get("verdict")),
                       "evidence": [e for e in (ev if isinstance(ev, list) else [ev]) if isinstance(e, (int, str))]})
    prob = obj.get("hallucination_probability")
    try:
        prob = min(max(float(prob), 0.0), 100.0) / 100
    except (TypeError, ValueError):
        prob = None
    return {"claims": claims, "probability": prob, "missing_info": str(obj.get("missing_info") or ""),
            "parse_failed": False}


def summarize(v: dict) -> dict:
    """İddia etiketlerinden cevap düzeyinde karar."""
    n = {k: sum(c["verdict"] == k for c in v["claims"]) for k in VERDICTS}
    flagged = (n["contradicted"] + n["not_enough_info"]) > 0
    prob = v["probability"]
    if prob is None:  # model olasılık vermediyse iddia oranından türet
        prob = (n["contradicted"] + n["not_enough_info"]) / max(1, len(v["claims"])) if v["claims"] else 0.5
    # Skor iki bilgiyi birleştirir: ikili karar (iddia etiketleri) ana sinyaldir, modelin verdiği
    # olasılık aynı karar içindeki sıralamayı belirler. Böylece skor >= 0,5 <=> en az bir sorunlu iddia.
    score = 0.5 + 0.5 * prob if flagged else 0.5 * prob
    if v.get("parse_failed"):  # model geçerli JSON vermedi: karar yok, nötr skor
        score = 0.5
    return {"flagged": flagged, "n_supported": n["supported"], "n_contradicted": n["contradicted"],
            "n_not_enough_info": n["not_enough_info"], "score": round(score, 4)}


def verify(llm, answer: str, sources: str, task: str = "", max_tokens: int = 700, prompt: str | None = None) -> dict:
    """Verification Agent'ın ana fonksiyonu: cevabı kaynaklarla karşılaştırır.

    llm    : LLM istemcisi (src/llm/client.py)
    answer : kontrol edilecek cevap
    sources: numaralı kaynak metni ([1] ..., [2] ...)
    task   : cevabın ne için yazıldığını anlatan kısa cümle
    prompt : istem şablonu; None ise deneydeki P.VERIFY (demo P.VERIFY_STRICT verir)
    Döner: iddialar + etiket sayıları + flagged (halüsinasyon var mı) + score (0-1).
    """
    prompt = (prompt or P.VERIFY).format(task=task, sources=sources, answer=answer)
    raw = llm.chat([{"role": "user", "content": prompt}], max_tokens=max_tokens)
    v = parse_verification(raw)
    return {**v, **summarize(v), "raw": raw}


def spans_in(response: str, claims: list[dict]) -> list[tuple[int, int]]:
    """Sorunlu iddiaların 'span' metinlerini cevap içinde bulup karakter aralıklarına çevirir."""
    out = []
    low = response.lower()
    for c in claims:
        if c["verdict"] == "supported":
            continue
        s = c["span"].strip().strip('"').strip()
        if len(s) < 3:
            continue
        i = response.find(s)
        if i < 0:
            i = low.find(s.lower())
        if i >= 0:
            out.append((i, i + len(s)))
    return out


# RAGTruth görev türüne göre Verification Agent'a verilen kısa açıklama
RAGTRUTH_TASK = {
    "QA": "The ANSWER was written to answer this question using the SOURCES: {question}",
    "Summary": "The ANSWER is a summary of the news article given as SOURCES.",
    "Data2txt": "The ANSWER is an overview of a business written from the structured data given as SOURCES.",
}


def truncate_words(text: str, max_words: int) -> str:
    """Metni en fazla max_words sözcükte keser (uzun kaynaklar istem sınırını aşmasın diye)."""
    w = text.split()
    return text if len(w) <= max_words else " ".join(w[:max_words]) + " [...]"


def verify_ragtruth(llm, task: str, question: str | None, context: str, response: str,
                    max_context_words: int = 1500) -> dict:
    """RAGTruth örneği için run_baseline.py ile uyumlu çıktı: score + işaretlenen aralıklar."""
    v = verify(llm, response, truncate_words(context, max_context_words),
               task=RAGTRUTH_TASK[task].format(question=question or ""))
    spans = spans_in(response, v["claims"])
    # evaluate.py span F1 için 'sentences' alanında eşik üstü aralıkları bekler
    sentences = [{"start": s, "end": e, "score": 1.0} for s, e in spans]
    return {"score": v["score"], "flagged": v["flagged"], "parse_failed": v["parse_failed"],
            "n_claims": len(v["claims"]), "n_contradicted": v["n_contradicted"],
            "n_not_enough_info": v["n_not_enough_info"], "sentences": sentences, "raw": v["raw"]}
