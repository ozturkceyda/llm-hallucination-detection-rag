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
    assert D.load_examples(tmp_path) == D.EXAMPLES_TR + D.EXAMPLES


def test_streamlit_app_end_to_end(monkeypatch):
    st_testing = pytest.importorskip("streamlit.testing.v1")
    import src.llm.client as client
    import src.retrieval.index as idx
    import src.retrieval.wikipedia as wiki

    class FakeClient(TranslatingLLM):
        def __init__(self, provider, model, **kw):
            super().__init__(verdicts=[["supported", "contradicted"], ["supported"]])

    monkeypatch.setattr(client, "LLMClient", FakeClient)
    monkeypatch.setattr(idx, "STEmbedder", lambda name=None: HashEmbedder())
    monkeypatch.setattr(wiki, "WikiClient", FakeWiki)
    monkeypatch.setenv("GROQ_API_KEY", "test")
    monkeypatch.setattr(D, "load_examples", lambda root: D.EXAMPLES_TR + D.EXAMPLES)
    path = os.path.join(os.path.dirname(__file__), "..", "app", "streamlit_app.py")
    at = st_testing.AppTest.from_file(path, default_timeout=60).run()
    assert not at.exception
    at.selectbox(key="example").select(D.EXAMPLES_TR[0]).run()
    at.button(key="go").click().run()
    assert not at.exception, at.exception
    text = " ".join(m.value for m in at.markdown)
    assert "Correction Agent düzeltti" in text and "Yanlış (kaynakla çelişiyor)" in text
    assert "[TR] " in text and any("İngilizce soru" in c.value for c in at.caption)
    assert any("Güvenilirlik" in m.label for m in at.metric)


class TranslatingLLM(FakeLLM):
    """Çeviri istemlerini de cevaplayan sahte model: İngilizceye çeviri sabit, Türkçeye çeviri '[TR] ...'."""

    def chat(self, messages, **kw):
        p = messages[-1]["content"]
        if p.startswith("You are a translator") and "into natural English" in p:
            self.prompts.append(p)
            self.stats["calls"] += 1
            return "What happens if you eat watermelon seeds?"
        if p.startswith("You are a translator"):
            self.prompts.append(p)
            self.stats["calls"] += 1
            items = D.json.loads(p[p.index("["):p.rindex("]") + 1])
            return D.json.dumps(["[TR] " + x for x in items], ensure_ascii=False)
        return super().chat(messages, **kw)


def test_is_turkish():
    assert D.is_turkish("Karpuz çekirdeği yutarsanız ne olur?")
    assert D.is_turkish("Damarlar neden mavi gorunur, nedir bu?")
    assert not D.is_turkish("What happens to you if you eat watermelon seeds?")
    assert not D.is_turkish("Why do veins appear blue?")


def test_turkish_question_runs_english_pipeline_and_translates_back():
    llm = TranslatingLLM(verdicts=[["supported", "contradicted"], ["supported"]])
    idx = D.LiveWikiIndex(FakeWiki(), HashEmbedder())
    out = D.run_question(llm, idx, "Karpuz çekirdeği yutarsanız ne olur?")
    meta = out["_meta"]
    assert meta["turkish"] and meta["translated"] and meta["question_en"].startswith("What happens")
    # Deneydeki istemler İngilizce soruyla çalıştı
    assert any(p.startswith("You are a Research Agent") and "watermelon seeds?" in p for p in llm.prompts)
    m3 = out["m3"]
    assert m3["answer_tr"] == "[TR] " + m3["answer"] and m3["draft_tr"] == "[TR] " + m3["draft"]
    assert all(c["claim_tr"].startswith("[TR] ") for c in m3["final_check"]["claims"])
    assert out["m1"]["answer_tr"].startswith("[TR] ")
    # Çeviri yalnızca 2 ek çağrı: soru + tek toplu geri çeviri
    assert sum(p.startswith("You are a translator") for p in llm.prompts) == 2


def test_english_question_not_translated_and_bad_translation_falls_back():
    out = D.run_question(TranslatingLLM(), D.LiveWikiIndex(FakeWiki(), HashEmbedder()), "Why do veins appear blue?")
    assert not out["_meta"]["turkish"] and "answer_tr" not in out["m3"]
    # Model geçersiz JSON dönerse çeviri yapılmaz, İngilizce kalır (FakeLLM çeviri istemine düz metin döner)
    out = D.run_question(FakeLLM(), D.LiveWikiIndex(FakeWiki(), HashEmbedder()), "q?", language="tr")
    assert out["_meta"]["translated"] is False and "answer_tr" not in out["m3"]


def test_demo_uses_strict_prompts_experiments_keep_original():
    """Demo sıkı istemleri kullanır (abartılı iddia desteklenmiş sayılmaz); deney kodu eski istemlerle kalır."""
    from src.agent import prompts as P
    from src.agent.systems import build_m3, run_m3
    assert '"100%"' in P.VERIFY_STRICT and '"100%"' not in P.VERIFY
    assert "almost all" in P.CORRECT_STRICT and "almost all" not in P.CORRECT
    llm = FakeLLM(verdicts=[["contradicted"], ["supported"]])
    D.run_question(llm, D.LiveWikiIndex(FakeWiki(), HashEmbedder()), "What happens if you eat watermelon seeds?")
    ver = [p for p in llm.prompts if p.startswith("You are a Verification Agent")]
    cor = [p for p in llm.prompts if p.startswith("You are a Correction Agent")]
    assert ver and all("Be strict about strength" in p for p in ver)
    assert cor and all("Never state anything more strongly" in p for p in cor)
    # deney yolu (strict=False varsayılan) değişmedi
    llm2 = FakeLLM(verdicts=[["contradicted"]])
    run_m3(build_m3(llm2, D.LiveWikiIndex(FakeWiki(), HashEmbedder())), llm2, "What happens if you eat watermelon seeds?")
    assert not any("Be strict about strength" in p or "Never state anything more strongly" in p for p in llm2.prompts)
