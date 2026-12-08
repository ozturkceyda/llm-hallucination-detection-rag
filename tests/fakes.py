"""Testler için internet ve model gerektirmeyen sahte bileşenler."""
import hashlib
import re

import numpy as np


class FakeLLM:
    """İstemin türüne göre önceden belirlenmiş cevap döner ve gerçek istemci gibi sayaç tutar.

    verdicts: Verification Agent çağrılarında sırayla kullanılacak iddia etiketleri listeleri.
    """

    def __init__(self, verdicts=None, answer="Nothing happens; the seeds pass through your digestive system."):
        self.verdicts = list(verdicts or [["supported"]])
        self.answer = answer
        self.prompts = []
        self.stats = {"calls": 0, "cache_hits": 0, "api_seconds": 0.0, "prompt_tokens": 0, "completion_tokens": 0}

    def chat(self, messages, temperature=0.0, max_tokens=512, sample_index=0):
        p = messages[-1]["content"]
        self.prompts.append(p)
        self.stats["calls"] += 1
        self.stats["api_seconds"] += 0.5
        self.stats["prompt_tokens"] += len(p.split())
        self.stats["completion_tokens"] += 20
        if p.startswith("You are a Research Agent"):
            return '<think>hmm</think>```json\n{"queries": ["watermelon seeds digestion", "swallowing seeds myth"]}\n```'
        if p.startswith("You are a Verification Agent"):
            vs = self.verdicts.pop(0) if len(self.verdicts) > 1 else self.verdicts[0]
            claims = ", ".join(f'{{"claim": "c{i}", "span": "seeds pass", "verdict": "{v}", "evidence": [1]}}'
                               for i, v in enumerate(vs))
            prob = 80 if any(v != "supported" for v in vs) else 10
            return f'{{"claims": [{claims}], "hallucination_probability": {prob}, "missing_info": "digestion facts"}}'
        if p.startswith("You are a Correction Agent"):
            return "I could not find enough evidence in the sources to answer this reliably."
        return self.answer


class HashEmbedder:
    """Sözcük torbası + hashing ile deterministik, normalize vektörler (gerçek gömme modeli yerine)."""

    def __init__(self, dim=256):
        self.dim = dim

    def encode(self, texts, is_query=False):
        out = np.zeros((len(texts), self.dim), dtype="float32")
        for i, t in enumerate(texts):
            for w in re.findall(r"[a-z]+", t.lower()):
                out[i, int(hashlib.md5(w.encode()).hexdigest(), 16) % self.dim] += 1
        n = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.maximum(n, 1e-9)


PAGES = [
    {"title": "Watermelon", "pageid": 1, "revid": 10, "url": "https://en.wikipedia.org/wiki/Watermelon",
     "text": "Watermelon is a flowering plant. It is widely grown.\n== Seeds ==\nWatermelon seeds pass through "
             "the digestive system if swallowed. They do not grow in the stomach.\n== References ==\nSome refs."},
    {"title": "Moon landing", "pageid": 2, "revid": 20, "url": "https://en.wikipedia.org/wiki/Moon_landing",
     "text": "Apollo 11 landed humans on the Moon in July 1969. Neil Armstrong was the first to walk on it."},
]
