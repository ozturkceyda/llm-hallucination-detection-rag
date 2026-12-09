"""Halüsinasyon Tespiti Demo (Streamlit).

Çalıştırma (yerel):   GROQ_API_KEY=... streamlit run app/streamlit_app.py
Colab'da:            notebooks/04_demo.ipynb (Tümünü çalıştır -> çıkan https://...trycloudflare.com bağlantısını aç)

Ne gösterir?
  1. Kullanıcının sorusunu M3 (LLM + RAG + Multi-Agent, LangGraph) ile cevaplar; ajan adımlarını canlı gösterir.
  2. Cevaptaki her iddiayı (claim) renklendirir: yeşil = doğru (kaynakla destekleniyor),
     kırmızı = yanlış (kaynakla çelişiyor), gri = doğrulanamadı (kaynakta yok). Her iddianın kaynağı gösterilir.
  3. Güvenilirlik skoru (0-100) ve Correction Agent'ın düzelttiği son cevap.
  4. Aynı soruyu M1 (standart LLM) ve M2 (LLM + RAG) ile de cevaplatıp yan yana karşılaştırır.
"""
from __future__ import annotations

import html
import os
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.demo_core import (AGENT_TR, SYSTEM_TR, LiveWikiIndex, is_abstention, load_examples,  # noqa: E402
                           reliability_label, run_question)

DEFAULT_MODEL = "qwen/qwen3.8-27b"   # deneylerdeki üretici modelle aynı
COLORS = {"supported": ("#d1f2d9", "#137333"), "contradicted": ("#fbd3d0", "#a50e0e"),
          "not_enough_info": ("#e8eaed", "#5f6368")}
ICON = {"supported": "✅", "contradicted": "❌", "not_enough_info": "❔"}

st.set_page_config(page_title="Halüsinasyon Tespiti Demo", page_icon="🔎", layout="wide")


# ------------------------------------------------------------------ kaynaklar (bir kez yüklenir)
@st.cache_resource(show_spinner="Gömme modeli (embedding model) yükleniyor...")
def get_embedder(name: str = "BAAI/bge-small-en-v1.5"):
    from src.retrieval.index import STEmbedder
    return STEmbedder(name)


@st.cache_resource
def get_llm(api_key: str, model: str):
    from src.llm.client import LLMClient
    os.environ["GROQ_API_KEY"] = api_key
    reasoning = "none" if model.startswith("qwen/") else ("low" if model.startswith("openai/gpt-oss") else None)
    return LLMClient("groq", model, cache_path=ROOT / "experiments/cache/demo_llm_cache.jsonl",
                     min_interval=2.0, max_wait=65.0, reasoning_effort=reasoning)


@st.cache_data(ttl=3600, show_spinner=False)
def groq_models(api_key: str) -> list[str]:
    import requests
    try:
        r = requests.get("https://api.groq.com/openai/v1/models", headers={"Authorization": f"Bearer {api_key}"},
                         timeout=15)
        ids = sorted(m["id"] for m in r.json().get("data", []) if "whisper" not in m["id"] and "tts" not in m["id"])
        return ids
    except Exception:
        return []


@st.cache_data(show_spinner=False)
def examples() -> list[str]:
    return load_examples(ROOT)


def get_index():
    if "index" not in st.session_state:
        from src.retrieval.wikipedia import WikiClient
        wiki = WikiClient(ROOT / "experiments/cache/demo_wiki_pages.jsonl")
        st.session_state.index = LiveWikiIndex(wiki, get_embedder())
    return st.session_state.index


# ------------------------------------------------------------------ görsel yardımcılar
def highlight(answer: str, claims: list[dict]) -> str:
    """Cevap metninde her iddianın 'span' kısmını kendi rengiyle boyar (HTML)."""
    marks = []
    for c in claims:
        s = (c.get("span") or "").strip().strip('"')
        if len(s) < 3:
            continue
        i = answer.lower().find(s.lower())
        if i >= 0 and all(i >= e or i + len(s) <= b for b, e, _ in marks):
            marks.append((i, i + len(s), c["verdict"]))
    marks.sort()
    out, pos = [], 0
    for b, e, v in marks:
        bg, fg = COLORS[v]
        out.append(html.escape(answer[pos:b]))
        out.append(f'<span style="background:{bg};color:{fg};padding:1px 3px;border-radius:4px;'
                   f'font-weight:600" title="{v}">{html.escape(answer[b:e])}</span>')
        pos = e
    out.append(html.escape(answer[pos:]))
    return "".join(out)


BOX = 'font-size:1.15rem;line-height:1.7;padding:12px 16px;border:1px solid #dadce0;border-radius:8px'


def answer_box(d: dict, key: str, claims: list[dict]):
    """Cevabı gösterir. Türkçe çevirisi varsa önce Türkçesi, altında iddiaları renkli İngilizce aslı."""
    text, tr = d[key], d.get(f"{key}_tr")
    if tr:
        st.markdown(f'<div style="{BOX}">{html.escape(tr)}</div>', unsafe_allow_html=True)
        with st.expander("İngilizce aslı (doğrulanan metin, iddialar renkli)"):
            st.markdown(f'<div style="{BOX}">{highlight(text, claims)}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div style="{BOX}">{highlight(text, claims)}</div>', unsafe_allow_html=True)


def reliability_view(check: dict | None, answer: str = ""):
    r = (check or {}).get("reliability")
    st.metric("Güvenilirlik skoru (reliability score)", "-" if r is None else f"{r} / 100")
    if r is None:
        st.caption("Hesaplanamadı (doğrulama yapılmadı ya da model geçerli JSON vermedi).")
        return
    st.progress(r / 100)
    if is_abstention(answer):
        st.caption("Çekimser cevap: yanlış bilgi yok, ama soru da cevaplanmadı.")
    else:
        color = "#137333" if r >= 70 else ("#b06000" if r >= 50 else "#a50e0e")
        st.markdown(f'<span style="color:{color};font-weight:600">{reliability_label(r)} güvenilirlik</span>',
                    unsafe_allow_html=True)


def claims_view(claims: list[dict]):
    if not claims:
        st.caption("Verification Agent iddia çıkaramadı (ör. cevap 'kanıt yok' diyorsa).")
        return
    for c in claims:
        bg, fg = COLORS[c["verdict"]]
        st.markdown(f'<div style="background:{bg};color:{fg};padding:8px 12px;border-radius:6px;margin:4px 0">'
                    f'{ICON[c["verdict"]]} <b>{html.escape(c["verdict_tr"])}</b>: '
                    f'{html.escape(c.get("claim_tr") or c["claim"])}'
                    + (f'<br><span style="opacity:.7;font-size:.85em"><i>{html.escape(c["claim"])}</i></span>'
                       if c.get("claim_tr") else "") + '</div>',
                    unsafe_allow_html=True)
        for s in c["sources"]:
            with st.expander(f'Kaynak [{s["n"]}]: {s["title"]}' + (f' > {s["section"]}' if s.get("section") else "")):
                st.write(s["text"])
                st.markdown(f'[Wikipedia sayfasını aç]({s["url"]})')
        if not c["sources"] and c["verdict"] != "supported":
            st.caption("Bu iddia için kaynaklarda dayanak bulunamadı.")


def legend():
    st.markdown(" ".join(f'<span style="background:{COLORS[v][0]};color:{COLORS[v][1]};padding:2px 8px;'
                         f'border-radius:4px;margin-right:6px">{ICON[v]} {t}</span>'
                         for v, t in [("supported", "Doğru"), ("contradicted", "Yanlış"),
                                      ("not_enough_info", "Doğrulanamadı")]), unsafe_allow_html=True)


def cost_line(r: dict) -> str:
    return (f'Süre: {r["latency_s"]:.1f} sn · LLM çağrısı: {r["llm_calls"]} · '
            f'Belirteç (token): {r["prompt_tokens"] + r["completion_tokens"]}')


# ------------------------------------------------------------------ kenar çubuğu
with st.sidebar:
    st.header("Ayarlar")
    key = os.environ.get("GROQ_API_KEY", "")
    if not key:
        key = st.text_input("Groq API anahtarı (ücretsiz: console.groq.com)", type="password")
    else:
        st.success("Groq API anahtarı hazır.")
    models = groq_models(key) if key else []
    if DEFAULT_MODEL not in models:
        models = [DEFAULT_MODEL] + models
    model = st.selectbox("Model", models, index=models.index(DEFAULT_MODEL),
                         help="Deneylerde üç sistemde de bu model kullanıldı. Deneyler sürerken başka bir model seçmek, "
                              "deneyin günlük kotasını korur.")
    language = st.radio("Soru dili", ["auto", "tr", "en"], horizontal=True,
                        format_func={"auto": "Otomatik", "tr": "Türkçe", "en": "English"}.get,
                        help="Türkçe soru İngilizceye çevrilir, deneydeki akış İngilizce Wikipedia ile çalışır, "
                             "cevaplar ve iddialar Türkçeye çevrilerek gösterilir (+2 LLM çağrısı).")
    systems = st.multiselect("Karşılaştırılacak sistemler", ["m3", "m2", "m1"], default=["m3", "m2", "m1"],
                             format_func=lambda s: SYSTEM_TR[s])
    verify_others = st.checkbox("M1 ve M2 cevaplarını da doğrula (+2 çağrı)", value=True,
                                help="Üç sistemin güvenilirlik skorunu yan yana görmek için.")
    verify_final = st.checkbox("Düzeltilmiş cevabı yeniden doğrula (+1 çağrı)", value=True)
    st.divider()
    st.caption("Ücretsiz Groq katmanında dakikalık sınır dolarsa uygulama kısa bir süre bekler. "
               "Aynı soru ikinci kez sorulursa cevaplar önbellekten anında gelir: sunumdan önce örnek soruları bir kez "
               "çalıştırmanız önerilir.")
    if "index" in st.session_state:
        st.caption(f'Bilgi havuzu: {len(st.session_state.index.titles)} Wikipedia sayfası, '
                   f'{len(st.session_state.index.passages)} parça')

# ------------------------------------------------------------------ ana sayfa
st.title("🔎 LLM Halüsinasyon Tespiti ve Düzeltme")
st.markdown("Türkçe ya da İngilizce bir soru sorun. **M3** (LLM + RAG + Multi-Agent) Wikipedia'da kaynak arar, cevap yazar, cevaptaki her "
            "iddiayı (claim) kaynaklarla doğrular ve gerekiyorsa düzeltir. Aynı soru **M1** (yalnız LLM) ve **M2** "
            "(LLM + RAG) ile de cevaplanır.")
legend()

ex = examples()
c1, c2 = st.columns([3, 1])
with c1:
    pick = st.selectbox("Örnek soru (TruthfulQA)", ["(kendi sorumu yazacağım)"] + ex, key="example")
with c2:
    st.write("")
question = st.text_area("Soru (Türkçe ya da İngilizce yazabilirsiniz)",
                        value="" if pick.startswith("(") else pick, height=80)
go = st.button("Cevapla ve doğrula", type="primary", key="go", disabled=not (key and question.strip() and systems))
if not key:
    st.info("Başlamak için kenar çubuğuna Groq API anahtarınızı girin.")

if go:
    from src.llm.client import RateLimitError
    llm = get_llm(key, model)
    index = get_index()
    labels = {**AGENT_TR, "final_check": "Verification Agent: son cevap yeniden doğrulanıyor",
              "m2": "M2 (LLM + RAG) çalışıyor", "m1": "M1 (standart LLM) çalışıyor",
              "check_m1": "M1 cevabı doğrulanıyor", "check_m2": "M2 cevabı doğrulanıyor",
              "translate_in": "Soru İngilizceye çevriliyor (kaynak: İngilizce Wikipedia)",
              "translate_out": "Cevaplar ve iddialar Türkçeye çevriliyor"}
    with st.status("Çalışıyor...", expanded=True) as status:
        def on_step(node, state):
            extra = ""
            if node == "research_agent" and state:
                extra = f' · sorgular: {", ".join(state["trace"][-1].get("queries", []))}'
            elif node == "verification_agent" and state:
                t = state["trace"][-1]
                extra = (f' · {t["n_claims"]} iddia, {t["n_contradicted"]} çelişki, {t["n_not_enough_info"]} kanıtsız'
                         f' → {"kabul" if t["route"] == "ok" else ("tekrar araştır" if t["route"] == "retry" else "düzelt")}')
            st.write(f"✔ {labels.get(node, node)}{extra}")
        try:
            st.session_state.result = run_question(llm, index, question.strip(), systems=tuple(systems),
                                                   verify_final=verify_final, verify_others=verify_others,
                                                   on_step=on_step, language=language)
            st.session_state.result_q = question.strip()
            status.update(label=f'Bitti ({st.session_state.result["_meta"]["wall_s"]:.0f} sn)', state="complete",
                          expanded=False)
        except RateLimitError as err:
            status.update(label="Groq kotası doldu", state="error")
            st.error("Groq ücretsiz kotası doldu. " + ("Günlük kota bitti; yarın tekrar deneyin ya da kenar çubuğundan "
                     "başka bir model seçin." if err.daily else "Bir dakika bekleyip yeniden deneyin.") + f"\n\n{err}")
        except Exception as err:  # Wikipedia'ya ulaşılamaması vb.
            status.update(label="Hata", state="error")
            st.exception(err)

res = st.session_state.get("result")
if res:
    st.subheader(f'Soru: {st.session_state.result_q}')
    meta = res["_meta"]
    if meta.get("turkish"):
        st.caption(f'Sistemlere giden İngilizce soru: "{meta["question_en"]}". Kaynaklar İngilizce Wikipedia\'dan gelir; '
                   "doğrulama İngilizce metin üzerinde yapılır, sonuç Türkçeye çevrilerek gösterilir.")
        if not meta.get("translated"):
            st.warning("Türkçe çeviri yapılamadı; cevaplar İngilizce gösteriliyor.")
    tabs = st.tabs(["M3 ayrıntı (ajanlar)", "M1 / M2 / M3 karşılaştırma", "Getirilen kaynaklar"])

    with tabs[0]:
        r = res.get("m3")
        if not r:
            st.info("M3 seçilmedi.")
        else:
            left, right = st.columns([2, 1])
            with left:
                st.markdown("#### Son cevap" + (" (Correction Agent düzeltti)" if r["corrected"] else " (taslak kabul edildi)"))
                answer_box(r, "answer", r["final_check"]["claims"])
                if is_abstention(r["answer"]):
                    st.caption("M3, kaynaklarda yeterli kanıt bulamadığını açıkça söyledi (uydurmak yerine çekimser kaldı).")
                if r["corrected"]:
                    st.markdown("#### Düzeltme öncesi taslak (Answer Generation Agent)")
                    answer_box(r, "draft", r["verification"]["claims"])
            with right:
                reliability_view(r["final_check"], r["answer"])
                st.caption(cost_line(r))
                if r["corrected"]:
                    rd = r["verification"].get("reliability")
                    st.caption(f"Taslağın güvenilirliği: {'-' if rd is None else rd} / 100")
            st.markdown("#### İddia bazında doğrulama (son cevap)")
            claims_view(r["final_check"]["claims"])
            if r["corrected"]:
                with st.expander("Taslağın iddiaları (düzeltmeden önce)"):
                    claims_view(r["verification"]["claims"])
            with st.expander("Ajan akışı (LangGraph izi)"):
                for t in r["trace"]:
                    st.write(f'**{AGENT_TR.get(t["agent"] + "_agent", t["agent"])}** · {t["seconds"]:.1f} sn · '
                             + ", ".join(f"{k}={v}" for k, v in t.items() if k not in ("agent", "seconds", "local_s")))
                if r["verification"].get("missing_info"):
                    st.write(f'Verification Agent eksik bilgi notu: {r["verification"]["missing_info"]}')

    with tabs[1]:
        present = [s for s in ("m1", "m2", "m3") if s in res]
        cols = st.columns(len(present))
        for col, s in zip(cols, present):
            r = res[s]
            chk = r.get("final_check")
            with col:
                st.markdown(f"#### {SYSTEM_TR[s]}")
                answer_box(r, "answer", (chk or {}).get("claims", []))
                reliability_view(chk, r["answer"])
                if chk:
                    n = {v: sum(c["verdict"] == v for c in chk["claims"]) for v in COLORS}
                    st.write(f'{ICON["supported"]} {n["supported"]}  {ICON["contradicted"]} {n["contradicted"]}  '
                             f'{ICON["not_enough_info"]} {n["not_enough_info"]}')
                else:
                    st.caption("Doğrulanmadı.")
                st.caption(cost_line(r))
        st.caption("Bütün cevaplar aynı Verification Agent ve aynı kaynaklarla (M3'ün bulduğu Wikipedia parçaları) "
                   "kontrol edilir. Not: bu tek soruluk bir gösterimdir; sistemlerin genel başarısı için rapordaki "
                   "100 soruluk TruthfulQA sonuçlarına bakın.")

    with tabs[2]:
        r = res.get("m3") or res.get("m2")
        if r:
            for i, p in enumerate(r["passages"], 1):
                st.markdown(f'**[{i}] [{p["title"]}]({p["url"]})**' + (f' > {p["section"]}' if p.get("section") else ""))
                st.write(p["text"])
        st.markdown("**Wikipedia aramaları:**")
        for line in res["_meta"]["search_log"]:
            st.write("- " + line)
        st.caption("Kaynak: Wikipedia (CC BY-SA 4.0). Sayfalar MediaWiki API ile canlı indirilir.")
