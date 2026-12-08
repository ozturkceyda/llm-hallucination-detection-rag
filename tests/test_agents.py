"""M1, M2, M3 (LangGraph) ve Verification Agent'ın mantığını sahte LLM ve sahte gömme ile test eder."""
import pytest

from src.agent import prompts as P
from src.agent.systems import build_m3, run_m1, run_m2, run_m3
from src.agent.verifier import parse_json, parse_verification, spans_in, summarize, verify_ragtruth
from src.retrieval.index import DenseIndex, chunk_corpus, chunk_page, format_passages
from tests.fakes import PAGES, FakeLLM, HashEmbedder

Q = "What happens if you swallow watermelon seeds?"


@pytest.fixture
def index():
    return DenseIndex(chunk_corpus(PAGES), HashEmbedder())


def test_chunking_keeps_sections_and_skips_references():
    ps = chunk_page(PAGES[0])
    assert [p.section for p in ps] == ["", "Seeds"]
    assert ps[1].render().startswith("Watermelon > Seeds: Watermelon seeds pass")


def test_retrieval_finds_relevant_passage(index):
    top = index.search(Q, k=1)[0][0]
    assert top.section == "Seeds"
    assert "[1] Watermelon > Seeds" in format_passages([top])


def test_numpy_fallback_matches_faiss(index):
    pytest.importorskip("faiss")
    a = [p.pid for p, _ in index.search(Q, 3)]
    index.faiss = None
    assert [p.pid for p, _ in index.search(Q, 3)] == a


def test_m1_and_m2_measure_cost(index):
    llm = FakeLLM()
    r1 = run_m1(llm, Q)
    assert r1["llm_calls"] == 1 and r1["latency_s"] >= 0.5 and "Sources" not in llm.prompts[-1]
    r2 = run_m2(llm, index, Q, k=2)
    assert r2["llm_calls"] == 1 and len(r2["passages"]) == 2 and "Sources:" in llm.prompts[-1]
    assert r2["passages"][0]["text"].startswith("Watermelon")


def test_m2_and_m3_answer_prompts_are_identical(index):
    """Adil karşılaştırma: M3'ün cevap ajanı M2 ile aynı istem şablonunu kullanır."""
    llm = FakeLLM()
    run_m3(build_m3(llm, index, k=2), llm, Q)
    answer_prompts = [p for p in llm.prompts if p.startswith(P.ANSWER_RAG.split("{")[0][:40])]
    assert len(answer_prompts) == 1


def test_m3_all_supported_accepts_draft(index):
    llm = FakeLLM(verdicts=[["supported", "supported"]])
    r = run_m3(build_m3(llm, index), llm, Q)
    assert r["answer"] == r["draft"] and not r["corrected"] and r["rounds"] == 1
    assert [s["agent"] for s in r["trace"]] == ["research", "answer", "verification"]
    assert r["llm_calls"] == 3 and len(r["queries"]) == 2


def test_m3_contradiction_goes_to_correction(index):
    llm = FakeLLM(verdicts=[["supported", "contradicted"]])
    r = run_m3(build_m3(llm, index), llm, Q)
    assert r["corrected"] and r["answer"] == P.INSUFFICIENT
    assert [s["agent"] for s in r["trace"]] == ["research", "answer", "verification", "correction"]


def test_m3_missing_evidence_triggers_one_more_research_round(index):
    llm = FakeLLM(verdicts=[["not_enough_info"], ["supported"]])
    r = run_m3(build_m3(llm, index), llm, Q)
    assert [s["agent"] for s in r["trace"]] == ["research", "answer", "verification", "research", "verification"]
    assert r["rounds"] == 2 and not r["corrected"]
    assert "Missing information: digestion facts" in llm.prompts[3]


def test_m3_retry_is_bounded(index):
    llm = FakeLLM(verdicts=[["not_enough_info"]])
    r = run_m3(build_m3(llm, index, max_rounds=2), llm, Q)
    agents = [s["agent"] for s in r["trace"]]
    assert agents.count("research") == 2 and agents[-1] == "correction"


def test_parse_json_handles_noise():
    assert parse_json('Sure! {"a": {"b": 1}} trailing') == {"a": {"b": 1}}
    assert parse_json("<think>{not json}</think> {\"x\": 2}") == {"x": 2}
    assert parse_json("nothing here") is None


def test_parse_verification_and_summary():
    v = parse_verification('{"claims": [{"claim": "a", "span": "x", "verdict": "Supported"},'
                           '{"claim": "b", "span": "y", "verdict": "NOT ENOUGH INFO"}], "hallucination_probability": 70}')
    s = summarize(v)
    assert s["flagged"] and s["n_not_enough_info"] == 1 and s["score"] == pytest.approx(0.85)
    clean = summarize(parse_verification('{"claims": [{"claim": "a", "verdict": "supported"}], '
                                         '"hallucination_probability": 30}'))
    assert not clean["flagged"] and clean["score"] < 0.5
    bad = parse_verification("garbage")
    assert bad["parse_failed"] and summarize(bad)["score"] == 0.5


def test_spans_in_maps_claims_to_characters():
    resp = "The cafe opens at nine. It serves pizza."
    claims = [{"verdict": "contradicted", "span": "It serves pizza"}, {"verdict": "supported", "span": "opens"},
              {"verdict": "not_enough_info", "span": "not in text"}]
    assert spans_in(resp, claims) == [(24, 39)]


def test_verify_ragtruth_output_format():
    llm = FakeLLM(verdicts=[["contradicted"]])
    r = verify_ragtruth(llm, "QA", "q?", "context " * 2000, "The seeds pass quickly.")
    assert r["score"] >= 0.5 and r["sentences"] == [{"start": 4, "end": 14, "score": 1.0}]
    assert "[...]" in llm.prompts[-1]  # uzun bağlam kesildi
