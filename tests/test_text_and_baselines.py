from src.baselines.self_eval import parse_probability
from src.baselines.simple import lexical_unsupported
from src.text import split_sentences
from src.verification.nli import chunk_context


def test_split_sentences_keeps_offsets():
    t = "Anne Frank died in 1945. She was 15!\nThe camp was liberated."
    sents = split_sentences(t)
    assert [s for _, _, s in sents] == ["Anne Frank died in 1945.", "She was 15!", "The camp was liberated."]
    assert all(t[a:b] == s for a, b, s in sents)


def test_split_does_not_break_decimals():
    assert len(split_sentences("It costs 3.5 dollars. Cheap.")) == 2


def test_lexical_flags_unsupported_sentence():
    ctx = "The restaurant serves Indian food in Santa Barbara."
    r = lexical_unsupported(ctx, "It serves Indian food. It won a Michelin star in Paris.")
    assert r["sentences"][0]["score"] == 0.0 and r["sentences"][1]["score"] > 0.5


def test_parse_probability():
    assert parse_probability('{"hallucination_probability": 70, "reason": "x"}') == 0.7
    assert parse_probability("I think 30") == 0.3
    assert parse_probability("no number") is None


def test_chunk_context_respects_limit():
    ctx = " ".join(f"Sentence number {i} is here." for i in range(200))
    chunks = chunk_context(ctx, max_words=50)
    assert len(chunks) > 1 and all(len(c.split()) <= 60 for c in chunks)
