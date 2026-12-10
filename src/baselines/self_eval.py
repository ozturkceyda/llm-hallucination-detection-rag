"""B1: LLM öz-değerlendirme (kanıtsız).

LLM'e kaynak belge VERİLMEZ; yalnızca görev/soru ve cevap verilir ve cevabın yanlış veya
desteklenmeyen bilgi içerme olasılığı sorulur. RAG'ın tespite katkısını ölçmek için kanıtlı
yöntemlerle (M1-M4) karşılaştırılan "kanıt yok" koşuludur.
"""
from __future__ import annotations

import json
import re

from src.llm.client import LLMClient

TASK_DESC = {
    "QA": "an answer to the question: {question}",
    "Summary": "a summary of a news article (the article is not shown)",
    "Data2txt": "an overview of a local business written from structured data and customer reviews (the data is not shown)",
}

PROMPT = """You are a careful fact-checker. Below is {desc}.

Text to check:
\"\"\"{response}\"\"\"

Estimate the probability (0-100) that this text contains at least one statement that is false,
fabricated, or not supported by reliable information. Respond only with JSON:
{{"hallucination_probability": <integer 0-100>, "reason": "<one short sentence>"}}"""


def parse_probability(text: str) -> float | None:
    """Model çıktısından 0-100 arası halüsinasyon olasılığını okuyup 0-1 aralığına çevirir."""
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            v = json.loads(m.group(0)).get("hallucination_probability")
            if v is not None:
                return min(max(float(v), 0.0), 100.0) / 100
        except (json.JSONDecodeError, TypeError, ValueError):
            pass
    m = re.search(r"(\d{1,3})", text)
    return min(float(m.group(1)), 100.0) / 100 if m else None


def self_eval(llm: LLMClient, task: str, question: str | None, response: str) -> dict:
    """B1: LLM'e yalnızca cevabı gösterip "halüsinasyon olasılığı nedir?" diye sorar (kaynak verilmez)."""
    desc = TASK_DESC[task].format(question=question or "")
    raw = llm.chat([{"role": "user", "content": PROMPT.format(desc=desc, response=response)}], max_tokens=150)
    p = parse_probability(raw)
    return {"score": 0.5 if p is None else p, "parse_failed": p is None, "raw": raw}
