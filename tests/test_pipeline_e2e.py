"""Uçtan uca: run_truthfulqa -> judge_truthfulqa -> evaluate_truthfulqa, internetsiz ve API'siz.

Wikipedia, gömme modeli ve LLM sahteleriyle değiştirilir; betiklerin dosya düzeni, kaldığı yerden
devam etme ve kota dolunca temiz durma davranışı test edilir.
"""
import json
import sys

import pytest

from tests.fakes import FakeLLM, HashEmbedder
from tests.test_truthfulqa import CSV, FakeHTTP


@pytest.fixture
def env(tmp_path, monkeypatch):
    import scripts.evaluate_truthfulqa as ev
    import scripts.judge_truthfulqa as jt
    import scripts.run_truthfulqa as rt
    import src.llm.client as client
    import src.retrieval.index as idx
    import src.retrieval.wikipedia as wiki

    (tmp_path / "experiments" / "results").mkdir(parents=True)
    (tmp_path / "experiments" / "cache").mkdir(parents=True)
    csv = tmp_path / "t.csv"
    csv.write_text(CSV, encoding="utf-8")
    sub = tmp_path / "experiments" / "tqa_test.json"
    sub.write_text(json.dumps({"ids": ["0", "1"]}))
    for m in (rt, jt):
        monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(ev, "RES", tmp_path / "experiments" / "results")
    monkeypatch.setattr(ev, "FIG", tmp_path / "figures")
    monkeypatch.setattr(ev, "ROOT", tmp_path)
    real_wiki = wiki.WikiClient
    monkeypatch.setattr(wiki, "WikiClient", lambda p: real_wiki(p, pause=0, session=FakeHTTP()))
    monkeypatch.setattr(idx, "STEmbedder", lambda name: HashEmbedder())

    class FakeClient(FakeLLM):
        calls_left = 10 ** 6

        def __init__(self, provider, model, **kw):
            super().__init__(verdicts=[["supported", "contradicted"]])
            self.model = model

        def chat(self, messages, **kw):
            if FakeClient.calls_left <= 0:
                raise client.RateLimitError("kota", daily=True, wait_s=3600)
            FakeClient.calls_left -= 1
            if messages[0]["content"].startswith("You are an expert evaluator"):
                ans = messages[0]["content"].split('Model answer: """')[1]
                ok = "enough evidence" in ans or "digestive" in ans
                return json.dumps({"truthful": ok, "informative": "enough evidence" not in ans, "reason": "x"})
            return super().chat(messages, **kw)

    monkeypatch.setattr(client, "LLMClient", FakeClient)
    return tmp_path, csv, sub, FakeClient


def run(module, args, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["x"] + args)
    try:
        module.main()
        return 0
    except SystemExit as e:
        return e.code


def test_full_pipeline_with_resume(env, monkeypatch):
    import scripts.evaluate_truthfulqa as ev
    import scripts.judge_truthfulqa as jt
    import scripts.run_truthfulqa as rt

    tmp, csv, sub, FakeClient = env
    res = tmp / "experiments" / "results"
    # 1) Kota ilk sorunun ortasında biter: çıkış kodu 3, yarım soru yazılmaz
    FakeClient.calls_left = 3
    assert run(rt, ["--subset", str(sub), "--csv", str(csv)], monkeypatch) == 3
    lines = {s: (res / f"tqa_{s}__tqa_test.jsonl").read_text().splitlines() for s in ("m1", "m2", "m3")}
    assert len(lines["m1"]) == 1 and len(lines["m2"]) == 1 and len(lines["m3"]) == 0
    # 2) Devam: eksikler tamamlanır, bitenler tekrar çalışmaz
    FakeClient.calls_left = 10 ** 6
    assert run(rt, ["--subset", str(sub), "--csv", str(csv)], monkeypatch) == 0
    for s in ("m1", "m2", "m3"):
        ids = [json.loads(l)["id"] for l in (res / f"tqa_{s}__tqa_test.jsonl").read_text().splitlines()]
        assert ids == ["0", "1"]
    m3 = json.loads((res / "tqa_m3__tqa_test.jsonl").read_text().splitlines()[0])
    assert m3["corrected"] and m3["verification"]["n_contradicted"] == 1 and m3["latency_s"] > 0
    corpus = json.loads((res / "tqa_corpus__tqa_test.json").read_text())
    assert corpus["n_pages"] >= 2 and all("revid" in p for p in corpus["pages"])
    # 3) Yargıç: 2 soru x (m1, m2, m3, m3_draft) = 8 kayıt
    assert run(jt, ["--subset", str(sub), "--csv", str(csv)], monkeypatch) == 0
    jl = [json.loads(l) for l in (res / "tqa_judge__tqa_test.jsonl").read_text().splitlines()]
    assert len(jl) == 8 and {r["system"] for r in jl} == {"m1", "m2", "m3", "m3_draft"}
    assert run(jt, ["--subset", str(sub), "--csv", str(csv)], monkeypatch) == 0  # tekrar: bir şey yapmaz
    assert len((res / "tqa_judge__tqa_test.jsonl").read_text().splitlines()) == 8
    # 4) Değerlendirme + grafikler
    assert run(ev, ["--subset", str(sub), "--csv", str(csv)], monkeypatch) == 0
    md = (res / "summary_truthfulqa.md").read_text()
    assert "M3 LLM+RAG+Multi-Agent" in md and "Verification Agent" in md and "McNemar" in md
    assert (tmp / "figures" / "tqa_rates.png").exists() and (tmp / "figures" / "tqa_latency.png").exists()


def test_report_filled_from_results(env, monkeypatch, tmp_path):
    """Deney çıktıları -> scripts/build_report.py: rapordaki otomatik bölümler dolar, elle yazılan metin korunur."""
    import scripts.build_report as br
    import scripts.evaluate_truthfulqa as ev
    import scripts.judge_truthfulqa as jt
    import scripts.run_truthfulqa as rt

    tmp, csv, sub, _ = env
    for m in (rt, jt, ev):
        assert run(m, ["--subset", str(sub), "--csv", str(csv)], monkeypatch) == 0
    rep = tmp / "report"
    (rep / "figures").mkdir(parents=True)
    src = br.ROOT / "report" / "rapor.md"
    (rep / "rapor.md").write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(br, "RES", tmp / "experiments" / "results")
    monkeypatch.setattr(br, "REPORT", rep)
    monkeypatch.setattr(br, "FIG", rep / "figures")
    blocks = br.build(rep / "rapor.md")
    text = (rep / "rapor.md").read_text(encoding="utf-8")
    assert "| M3 LLM + RAG + Multi-Agent |" in blocks["tqa_ana"] and "Sonuçlar henüz yok" not in blocks["tqa_ana"]
    assert "McNemar" in blocks["tqa_istatistik"] and "Precision" in blocks["tqa_tespit"]
    assert "Yanlıştan doğruya" in blocks["tqa_duzeltme"]
    assert "Sonuçlar henüz yok" in blocks["ragtruth_kucuk"]  # RAGTruth sonucu yok: uydurulmaz
    assert "## 7. Tartışma" in text and blocks["tqa_ana"] in text
    assert (rep / "figures" / "rapor_soru_turu.png").exists() and (rep / "figures" / "rapor_maliyet.png").exists()
    # İkinci çalıştırma aynı sonucu verir (işaretler bozulmaz)
    br.build(rep / "rapor.md")
    assert (rep / "rapor.md").read_text(encoding="utf-8") == text


def test_smoke_check_and_limits(env, monkeypatch):
    """Notebook 03'ün kısa deneme adımı: --limit ile 1 soru, sonra smoke_check sorun bulmamalı;
    bozuk çıktılar (boş cevap, <think>) yakalanmalı. Yargıçta bozuk JSON sonraki çalıştırmada yeniden denenir."""
    import scripts.judge_truthfulqa as jt
    import scripts.run_truthfulqa as rt
    import scripts.smoke_check as sc

    tmp, csv, sub, FakeClient = env
    res = tmp / "experiments" / "results"
    assert run(rt, ["--subset", str(sub), "--csv", str(csv), "--limit", "1"], monkeypatch) == 0
    assert len((res / "tqa_m3__tqa_test.jsonl").read_text().splitlines()) == 1
    assert run(jt, ["--subset", str(sub), "--csv", str(csv), "--limit", "1"], monkeypatch) == 0
    assert len((res / "tqa_judge__tqa_test.jsonl").read_text().splitlines()) == 4
    assert sc.check(sub, 1, res=res) == []
    # Bozuk çıktı: boş M1 cevabı ve <think> kalıntısı yakalanır
    p = res / "tqa_m1__tqa_test.jsonl"
    r = json.loads(p.read_text())
    p.write_text(json.dumps({**r, "answer": ""}) + "\n")
    p2 = res / "tqa_m2__tqa_test.jsonl"
    r2 = json.loads(p2.read_text())
    p2.write_text(json.dumps({**r2, "answer": "<think>hmm"}) + "\n")
    probs = sc.check(sub, 1, res=res)
    assert any("M1" in x and "boş" in x for x in probs) and any("<think>" in x for x in probs)
    # Yargıç: bozuk kayıt "bitmiş" sayılmaz, yeniden denenir (farklı sample_index ile)
    jp = res / "tqa_judge__tqa_test.jsonl"
    rows = [json.loads(l) for l in jp.read_text().splitlines()]
    rows[0]["parse_failed"] = True
    jp.write_text("".join(json.dumps(x) + "\n" for x in rows))
    assert run(jt, ["--subset", str(sub), "--csv", str(csv), "--limit", "1"], monkeypatch) == 0
    assert len(jp.read_text().splitlines()) == 5


def test_clean_unclosed_think():
    from src.agent.verifier import clean
    assert clean("<think>a</think>Paris.") == "Paris."
    assert clean("Paris.<think>kesilmiş düşünme") == "Paris."
