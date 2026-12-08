"""Demo uygulaması (app/): arka uç fonksiyonları ve Streamlit arayüzü, internetsiz ve API'siz."""
import os

import pytest

from app import demo_core as D
from tests.fakes import PAGES, FakeLLM, HashEmbedder


class FakeWiki:
    def __init__(self, *a, **kw):
        self.searched = []

    def search(self, query, limit=3):
        self.searched.append(query)
        return [p["title"] for p in PAGES][:limit]

    def page(self, title):
        return next((p for p in PAGES if p["title"] == title), None)


def test_live_index_grows_and_searches():
    idx = D.LiveWikiIndex(FakeWiki(), HashEmbedder())
    hits = idx.search("watermelon seeds digestive", k=2)
    assert len(hits) == 2 and hits[0][0].title == "Watermelon"
    n = len(idx.passages)
    idx.search("moon landing", k=2)
    assert len(idx.passages) == n  # aynı sayfalar ikinci kez eklenmez
    assert idx.titles == {"Watermelon", "Moon landing"} and idx.log


def test_reliability():
    assert D.reliability({"score": 0.1, "parse_failed": False}) == 90
    assert D.reliability({"score": 0.5, "parse_failed": True}) is None
    assert D.reliability_label(90) == "Yüksek" and D.reliability_label(55) == "Orta" and D.reliability_label(10) == "Düşük"


def test_claims_with_sources_ignores_bad_indices():
    v = {"claims": [{"claim": "a", "span": "a", "verdict": "supported", "evidence": [1, 7, "x"]}]}
    out = D.claims_with_sources(v, [{"title": "T", "section": "", "url": "u", "text": "t", "pid": 0}])
    assert [s["n"] for s in out[0]["sources"]] == [1] and out[0]["verdict_tr"].startswith("Doğru")


@pytest.mark.parametrize("verdicts,corrected", [([["supported"]], False),
                                                ([["supported", "contradicted"], ["supported"]], True)])
def test_run_question_all_systems(verdicts, corrected):
    llm = FakeLLM(verdicts=verdicts)
    idx = D.LiveWikiIndex(FakeWiki(), HashEmbedder())
    steps = []
    out = D.run_question(llm, idx, "What happens if you eat watermelon seeds?",
                         on_step=lambda n, s: steps.append(n))
    m3 = out["m3"]
    assert m3["corrected"] is corrected
    assert steps[:3] == ["research_agent", "answer_agent", "verification_agent"]
    assert ("correction_agent" in steps) is corrected and ("final_check" in steps) is corrected
    assert m3["final_check"]["reliability"] is not None
    for c in m3["verification"]["claims"]:
        assert c["sources"] and c["sources"][0]["n"] == 1
    # M1 ve M2 de aynı doğrulayıcıyla kontrol edildi
    assert out["m1"]["final_check"]["claims"] and out["m2"]["final_check"]["claims"]
    assert out["m1"]["llm_calls"] == 1 and out["m2"]["passages"]
    assert out["_meta"]["search_log"]


def test_run_question_only_m1_no_check():
    out = D.run_question(FakeLLM(), D.LiveWikiIndex(FakeWiki(), HashEmbedder()), "q?", systems=("m1",))
    assert "final_check" not in out["m1"]  # kaynak yokken doğrulanamaz


def test_examples_without_data(tmp_path):
    assert D.load_examples(tmp_path)[:len(D.EXAMPLES)] == D.EXAMPLES


def test_streamlit_app_end_to_end(monkeypatch):
    st_testing = pytest.importorskip("streamlit.testing.v1")
    import src.llm.client as client
    import src.retrieval.index as idx
    import src.retrieval.wikipedia as wiki

    class FakeClient(FakeLLM):
        def __init__(self, provider, model, **kw):
            super().__init__(verdicts=[["supported", "contradicted"], ["supported"]])

    monkeypatch.setattr(client, "LLMClient", FakeClient)
    monkeypatch.setattr(idx, "STEmbedder", lambda name=None: HashEmbedder())
    monkeypatch.setattr(wiki, "WikiClient", FakeWiki)
    monkeypatch.setenv("GROQ_API_KEY", "test")
    monkeypatch.setattr(D, "load_examples", lambda root: list(D.EXAMPLES))
    path = os.path.join(os.path.dirname(__file__), "..", "app", "streamlit_app.py")
    at = st_testing.AppTest.from_file(path, default_timeout=60).run()
    assert not at.exception
    at.selectbox(key="example").select(D.EXAMPLES[0]).run()
    at.button(key="go").click().run()
    assert not at.exception, at.exception
    text = " ".join(m.value for m in at.markdown)
    assert "Correction Agent düzeltti" in text and "Yanlış (kaynakla çelişiyor)" in text
    assert any("Güvenilirlik" in m.label for m in at.metric)
