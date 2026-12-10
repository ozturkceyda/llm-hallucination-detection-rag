"""Colab GPU'sunda yerel çalışan küçük bir LLM (Hugging Face transformers).

B2 (SelfCheckGPT) cevap başına birden fazla örnek ister. Bunu ücretsiz API kotasıyla yapmak
günler sürer; T4 GPU'da 3B'lik bir model aynı işi kota olmadan yapar. Arayüz LLMClient ile
aynıdır, ek olarak tek seferde n örnek üreten chat_n vardır. Sonuçlar diske önbelleğe alınır.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


class LocalLLMClient:
    """Hugging Face modelini GPU'da çalıştıran istemci (yalnızca B2 / SelfCheckGPT için)."""
    def __init__(self, model: str = "Qwen/Qwen2.5-3B-Instruct",
                 cache_path: str | Path = "experiments/cache/local_llm_cache.jsonl", max_input_tokens: int = 3072):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.torch, self.model_name, self.max_input_tokens = torch, model, max_input_tokens
        self.tok = AutoTokenizer.from_pretrained(model)
        dtype = torch.float16 if torch.cuda.is_available() else torch.float32
        self.model = AutoModelForCausalLM.from_pretrained(model, torch_dtype=dtype, device_map="auto").eval()
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self._cache: dict[str, list[str]] = {}
        if self.cache_path.exists():
            for line in self.cache_path.open(encoding="utf-8"):
                r = json.loads(line)
                self._cache[r["key"]] = r["texts"]

    def chat_n(self, messages: list[dict], n: int, temperature: float = 1.0, max_tokens: int = 300) -> list[str]:
        """Aynı istem için n farklı örnek cevap üretir (sonuçlar önbelleğe alınır)."""
        key = hashlib.sha256(json.dumps([self.model_name, messages, n, temperature, max_tokens],
                                        ensure_ascii=False).encode()).hexdigest()
        if key in self._cache:
            return self._cache[key]
        prompt = self.tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        enc = self.tok(prompt, return_tensors="pt", truncation=True, max_length=self.max_input_tokens).to(self.model.device)
        sample = temperature > 0
        with self.torch.no_grad():
            out = self.model.generate(**enc, max_new_tokens=max_tokens, do_sample=sample,
                                      temperature=temperature if sample else None, top_p=0.95 if sample else None,
                                      num_return_sequences=n, pad_token_id=self.tok.eos_token_id)
        texts = [self.tok.decode(o[enc["input_ids"].shape[1]:], skip_special_tokens=True).strip() for o in out]
        self._cache[key] = texts
        with self.cache_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"key": key, "model": self.model_name, "texts": texts}, ensure_ascii=False) + "\n")
        return texts

    def chat(self, messages: list[dict], temperature: float = 0.0, max_tokens: int = 512, sample_index: int = 0) -> str:
        """Tek bir cevap döner (LLMClient ile aynı arayüz)."""
        return self.chat_n(messages, 1, temperature, max_tokens)[0]
