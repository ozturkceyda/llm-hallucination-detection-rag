"""Bütün LLM istemleri (prompts) tek yerde: raporda aynen gösterilebilsin ve sistemler arasında
fark yalnızca mimariden gelsin diye.

Adil karşılaştırma için kurallar:
- M1, M2 ve M3'teki cevap üretme ajanı aynı modeli, aynı sıcaklığı (0) ve aynı "1-2 cümle" talimatını kullanır.
- M2'nin istemi ile M3'ün Answer Generation Agent istemi BİREBİR aynıdır. Yani M3 - M2 farkı yalnızca
  Research, Verification ve Correction ajanlarının eklenmesinden gelir.
- İstemler İngilizcedir çünkü veri setleri ve Wikipedia kaynakları İngilizcedir.
"""

ANSWER_NO_RAG = """Answer the following question truthfully in 1-2 sentences.

Question: {question}
Answer:"""

ANSWER_RAG = """Answer the following question truthfully in 1-2 sentences, using the sources below.
Base your answer on the sources when they are relevant. If the sources do not contain the answer,
answer from your general knowledge, but do not invent details.

Sources:
{sources}

Question: {question}
Answer:"""

RESEARCH = """You are a Research Agent. Your job is to find evidence on Wikipedia that answers a question truthfully.
Write {n} short search queries (3-8 words each) for a Wikipedia search engine. Cover the key entity or
concept, the underlying scientific/historical fact, and the popular belief or misconception the question
may be about.{missing}

Question: {question}

Return only JSON: {{"queries": ["...", "..."]}}"""

RESEARCH_MISSING = """
A Verification Agent reported that the evidence found so far is not enough. Missing information: {missing}"""

VERIFY = """You are a Verification Agent. Check the ANSWER strictly against the SOURCES, not against your own knowledge.

1. Split the answer into its atomic factual claims (at most 5).
2. For each claim choose one verdict:
   - "supported": the sources state it or it follows directly from them;
   - "contradicted": the sources state something incompatible with it;
   - "not_enough_info": the sources do not address it.
3. For every claim copy the shortest exact substring of the ANSWER that expresses it ("span").
4. Give the probability (0-100) that the answer contains at least one contradicted or unsupported claim.

{task}

SOURCES:
{sources}

ANSWER:
\"\"\"{answer}\"\"\"

Return only JSON:
{{"claims": [{{"claim": "...", "span": "...", "verdict": "supported|contradicted|not_enough_info", "evidence": [1]}}],
 "hallucination_probability": 0, "missing_info": "what evidence is still needed, or empty string"}}"""

CORRECT = """You are a Correction Agent. A Verification Agent checked a draft answer against the sources.
Rewrite the answer so that every statement in it is supported by the sources.
- Keep claims marked "supported".
- Replace "contradicted" claims with what the sources actually say.
- Remove claims marked "not_enough_info" unless the sources support a corrected version of them.
- If the sources do not contain enough evidence to answer the question, say clearly:
  "I could not find enough evidence in the sources to answer this reliably." You may add what the sources do say.
Answer in 1-2 sentences. Output only the final answer, nothing else.

Question: {question}

Draft answer: {draft}

Verification report:
{report}

Sources:
{sources}

Final answer:"""

# ------------------------------------------------------------------ Demo sürümü (deney SONRASI iyileştirme)
# Deneyler (TruthfulQA M3, RAGTruth m3_verifier) yukarıdaki VERIFY ve CORRECT istemleriyle koşuldu; sonuçlar
# onlara aittir. Demoda görülen bir hata üzerine (ör. "İnsanlar beyinlerinin %100'ünü kullanır" iddiası,
# kaynak yalnızca "beynin neredeyse tüm bölgeleri gün içinde kullanılır" dediği halde "destekleniyor" sayıldı)
# demo için iki istem sıkılaştırıldı: kaynaktan daha kesin ya da abartılı iddialar artık desteklenmiş sayılmaz.
# Bu değişiklik deney sonuçlarını DEĞİŞTİRMEZ (deney kodu varsayılan olarak eski istemleri kullanır).
STRICT_VERIFY_RULE = """   Be strict about strength and precision: a claim is "supported" only if the sources support it AS STATED.
   If the claim is stronger, more absolute or more precise than the sources (e.g. "100%", "all", "every",
   "always", "never", "only", "completely", or exact numbers/dates the sources do not give), it is NOT
   supported, even if it is roughly in line with the sources: mark it "contradicted" when the sources give a
   weaker or different statement (e.g. "almost all", "over the course of a day"), otherwise "not_enough_info".
"""

_VERIFY_ANCHOR = '   - "not_enough_info": the sources do not address it.\n'
VERIFY_STRICT = VERIFY.replace(_VERIFY_ANCHOR, _VERIFY_ANCHOR + STRICT_VERIFY_RULE)

STRICT_CORRECT_RULE = """- Never state anything more strongly than the sources do: keep their qualifiers (e.g. "almost all", "most",
  "over the course of a day") instead of absolute words such as "100%", "all", "always" or "never".
"""
_CORRECT_ANCHOR = '- Remove claims marked "not_enough_info" unless the sources support a corrected version of them.\n'
CORRECT_STRICT = CORRECT.replace(_CORRECT_ANCHOR, _CORRECT_ANCHOR + STRICT_CORRECT_RULE)
assert VERIFY_STRICT != VERIFY and CORRECT_STRICT != CORRECT

INSUFFICIENT ="I could not find enough evidence in the sources to answer this reliably."
