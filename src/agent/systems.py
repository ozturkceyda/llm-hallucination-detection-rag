"""Karşılaştırılan üç sistem.

M1  Standart LLM       : soru -> LLM -> cevap (dış kaynak yok)
M2  LLM + RAG          : soru -> geri getirici (top-k Wikipedia parçası) -> LLM -> cevap
M3  LLM + RAG + Ajanlar: LangGraph ile kurulan çok ajanlı akış

    START -> Research Agent -> Answer Generation Agent -> Verification Agent -+-> (hepsi destekli) -> END
                  ^                                                           |
                  +---- (kanıt yetersiz, en fazla 1 kez daha araştır) <-------+
                                                                              +-> Correction Agent -> END

  Research Agent         : LLM ile 2 arama sorgusu yazar, soruyla birlikte 3 sorguyla FAISS'ten parça
                           getirir, en iyi parçaları birleştirir. İkinci turda doğrulayıcının
                           "eksik bilgi" notunu kullanarak yeni sorgular yazar.
  Answer Generation Agent: M2 ile aynı istemle taslak cevap yazar.
  Verification Agent     : taslağı iddialara böler, her iddiayı kaynaklarla karşılaştırır.
  Correction Agent       : sorunlu iddiaları kaynağa göre düzeltir ya da kanıt yoksa bunu açıkça söyler.

Her sistem aynı sözlüğü döner: answer, latency_s (LLM API süresi + yerel hesaplama; oran sınırı
beklemeleri hariç), llm_calls, tokens ve sisteme özel ayrıntılar (kaynaklar, iddialar, iz).
"""
from __future__ import annotations

import time
from typing import TypedDict

from src.agent import prompts as P
from src.agent.verifier import clean, parse_json, verify
from src.retrieval.index import format_passages


class Meter:
    """Bir sistem çalışırken LLM sayaçlarındaki artışı ve yerel hesaplama süresini ölçer."""

    def __init__(self, llm):
        self.llm = llm

    def __enter__(self):
        self.s0 = dict(self.llm.stats)
        self.t0 = time.perf_counter()
        self.local = 0.0
        return self

    def local_time(self, seconds: float) -> None:
        """Yerel hesaplama süresini (ör. FAISS araması) ölçülen süreye ekler."""
        self.local += seconds

    def result(self) -> dict:
        """Ölçüm sonucunu döner: süre (latency_s), LLM çağrı sayısı ve belirteç (token) sayıları."""
        d = {k: self.llm.stats[k] - self.s0[k] for k in self.s0}
        return {"latency_s": round(d["api_seconds"] + self.local, 3), "llm_calls": d["calls"],
                "prompt_tokens": d["prompt_tokens"], "completion_tokens": d["completion_tokens"],
                "local_s": round(self.local, 3), "wall_s": round(time.perf_counter() - self.t0, 3)}

    def __exit__(self, *exc):
        return False


def _ask(llm, prompt: str, max_tokens: int = 200) -> str:
    """LLM'e tek bir kullanıcı mesajı gönderir ve temizlenmiş cevap metnini döner."""
    return clean(llm.chat([{"role": "user", "content": prompt}], max_tokens=max_tokens))


def _passages_json(passages) -> list[dict]:
    """Passage nesnelerini sonuç dosyasına yazılabilecek sözlüklere çevirir."""
    return [{"pid": p.pid, "title": p.title, "section": p.section, "url": p.url, "text": p.render()}
            for p in passages]


# ---------------------------------------------------------------- M1
def run_m1(llm, question: str) -> dict:
    """M1 (Standart LLM): soruyu kaynak vermeden doğrudan LLM'e sorar.

    Döner: {"answer": cevap, "latency_s", "llm_calls", ...}
    """
    with Meter(llm) as m:
        answer = _ask(llm, P.ANSWER_NO_RAG.format(question=question))
    return {"answer": answer, **m.result()}


# ---------------------------------------------------------------- M2
def run_m2(llm, index, question: str, k: int = 4) -> dict:
    """M2 (LLM + RAG): soruya en benzer k Wikipedia parçasını bulur, cevabı bu kaynaklarla yazdırır.

    index: src/retrieval/index.py içindeki DenseIndex (FAISS geri getirici).
    Döner: cevap + kullanılan kaynaklar (passages) + benzerlik skorları + süre/maliyet.
    """
    with Meter(llm) as m:
        t = time.perf_counter()
        hits = index.search(question, k)
        m.local_time(time.perf_counter() - t)
        passages = [p for p, _ in hits]
        sources = format_passages(passages)
        answer = _ask(llm, P.ANSWER_RAG.format(sources=sources, question=question))
    return {"answer": answer, "passages": _passages_json(passages),
            "retrieval_scores": [round(s, 4) for _, s in hits], **m.result()}


# ---------------------------------------------------------------- M3 (LangGraph)
class AgentState(TypedDict, total=False):
    """M3 grafında ajanlar arasında taşınan ortak durum (her ajan bu sözlüğün bir kısmını günceller)."""
    question: str
    round: int                 # araştırma turu (1, 2)
    queries: list[str]
    passages: list            # Passage nesneleri
    draft: str
    verification: dict
    final: str
    route: str                 # "ok" | "retry" | "correct"
    trace: list[dict]          # her ajan adımı: ad, süre, kısa özet


def build_m3(llm, index, k: int = 4, n_queries: int = 2, max_passages: int = 6, max_rounds: int = 2,
             per_query_k: int = 3, strict: bool = False):
    """M3 akışını LangGraph StateGraph olarak kurar ve derlenmiş grafı döner.

    strict: True ise Verification ve Correction ajanları demo için sıkılaştırılmış istemleri kullanır
            (P.VERIFY_STRICT, P.CORRECT_STRICT). Deneyler varsayılanla (False) koşuldu.
    """
    verify_prompt = P.VERIFY_STRICT if strict else P.VERIFY
    correct_prompt = P.CORRECT_STRICT if strict else P.CORRECT
    from langgraph.graph import END, START, StateGraph

    def research_agent(state: AgentState) -> AgentState:
        """Research Agent: LLM'e arama sorguları yazdırır, FAISS'ten kanıt parçaları getirir."""
        t = time.perf_counter()
        rnd = state.get("round", 0) + 1
        missing = ""
        if rnd > 1:
            missing = P.RESEARCH_MISSING.format(missing=state["verification"].get("missing_info") or "unspecified")
        raw = llm.chat([{"role": "user", "content": P.RESEARCH.format(n=n_queries, question=state["question"],
                                                                        missing=missing)}], max_tokens=150)
        obj = parse_json(raw) or {}
        queries = [str(q) for q in (obj.get("queries") or []) if str(q).strip()][:n_queries]
        t_local = time.perf_counter()
        all_q = ([state["question"]] if rnd == 1 else []) + queries
        results = index.search_many(all_q, per_query_k if rnd == 1 else k) if all_q else []
        # Sorgu sonuçlarını sırayla iç içe geçirerek (round-robin) birleştir: her sorgudan en iyiler önce gelir
        old = list(state.get("passages") or [])
        merged, seen = [], {p.pid for p in old}
        for rank in range(max((len(r) for r in results), default=0)):
            for r in results:
                if rank < len(r) and r[rank][0].pid not in seen:
                    seen.add(r[rank][0].pid)
                    merged.append(r[rank][0])
        if rnd == 1:
            passages = merged[:k]
        else:  # ikinci tur: eski kanıtı koru, yenileri ekle
            passages = (old + merged)[:max_passages]
        local = time.perf_counter() - t_local
        step = {"agent": "research", "round": rnd, "queries": queries, "new_passages": len(passages) - len(old),
                "seconds": round(time.perf_counter() - t, 3), "local_s": round(local, 3)}
        return {"round": rnd, "queries": (state.get("queries") or []) + queries, "passages": passages,
                "trace": (state.get("trace") or []) + [step]}

    def answer_agent(state: AgentState) -> AgentState:
        """Answer Generation Agent: kaynaklara bakarak taslak cevap yazar (M2 ile aynı istem)."""
        t = time.perf_counter()
        draft = _ask(llm, P.ANSWER_RAG.format(sources=format_passages(state["passages"]), question=state["question"]))
        step = {"agent": "answer", "seconds": round(time.perf_counter() - t, 3)}
        return {"draft": draft, "trace": state["trace"] + [step]}

    def verification_agent(state: AgentState) -> AgentState:
        """Verification Agent: taslağı iddialara böler, kaynakla karşılaştırır ve sonraki adımı seçer.

        route: "ok" (hepsi destekli -> kabul), "retry" (kanıt eksik -> bir tur daha araştır),
        "correct" (çelişki var ya da tur hakkı bitti -> Correction Agent).
        """
        t = time.perf_counter()
        v = verify(llm, state["draft"], format_passages(state["passages"]),
                   task=f"The ANSWER was written to answer this question: {state['question']}", prompt=verify_prompt)
        if v["parse_failed"] or not v["flagged"]:
            route = "ok"
        elif v["n_contradicted"] == 0 and state["round"] < max_rounds:
            route = "retry"   # çelişki yok ama kanıt eksik: bir tur daha araştır
        else:
            route = "correct"
        step = {"agent": "verification", "round": state["round"], "flagged": v["flagged"],
                "n_claims": len(v["claims"]), "n_contradicted": v["n_contradicted"],
                "n_not_enough_info": v["n_not_enough_info"], "route": route,
                "seconds": round(time.perf_counter() - t, 3)}
        return {"verification": v, "route": route, "trace": state["trace"] + [step]}

    def correction_agent(state: AgentState) -> AgentState:
        """Correction Agent: doğrulama raporuna göre taslağı düzeltir; kanıt yoksa bunu açıkça söyler."""
        t = time.perf_counter()
        v = state["verification"]
        report = "\n".join(f'- "{c["claim"]}": {c["verdict"]} (sources: {c["evidence"]})' for c in v["claims"])
        final = _ask(llm, correct_prompt.format(question=state["question"], draft=state["draft"], report=report,
                                           sources=format_passages(state["passages"])))
        step = {"agent": "correction", "seconds": round(time.perf_counter() - t, 3)}
        return {"final": final or P.INSUFFICIENT, "trace": state["trace"] + [step]}

    def accept(state: AgentState) -> AgentState:
        """Taslak doğrulamadan geçti: son cevap = taslak."""
        return {"final": state["draft"]}

    g = StateGraph(AgentState)
    g.add_node("research_agent", research_agent)
    g.add_node("answer_agent", answer_agent)
    g.add_node("verification_agent", verification_agent)
    g.add_node("correction_agent", correction_agent)
    g.add_node("accept", accept)
    g.add_edge(START, "research_agent")
    # İlk turda araştırmadan sonra cevap yazılır; ikinci turda aynı taslak yeni kanıtla yeniden doğrulanır
    g.add_conditional_edges("research_agent", lambda s: "answer_agent" if s["round"] == 1 else "verification_agent",
                            ["answer_agent", "verification_agent"])
    g.add_edge("answer_agent", "verification_agent")
    g.add_conditional_edges("verification_agent",
                            lambda s: {"ok": "accept", "retry": "research_agent", "correct": "correction_agent"}[s["route"]],
                            ["accept", "research_agent", "correction_agent"])
    g.add_edge("accept", END)
    g.add_edge("correction_agent", END)
    return g.compile()


def run_m3(graph, llm, question: str) -> dict:
    """M3 (LLM + RAG + Multi-Agent): build_m3 ile kurulan LangGraph akışını bir soru için çalıştırır.

    Döner: son cevap, düzeltme öncesi taslak, düzeltildi mi (corrected), sorgular, kaynaklar,
    iddia düzeyinde doğrulama sonucu ve her ajan adımının izi (trace).
    """
    with Meter(llm) as m:
        s = graph.invoke({"question": question, "round": 0, "trace": []})
        m.local_time(sum(step.get("local_s", 0.0) for step in s["trace"]))
    v = s["verification"]
    return {"answer": s["final"], "draft": s["draft"], "corrected": s["final"] != s["draft"],
            "rounds": s["round"], "queries": s["queries"],
            "passages": _passages_json(s["passages"]),
            "verification": {k: v[k] for k in ("claims", "probability", "missing_info", "parse_failed", "flagged",
                                               "n_supported", "n_contradicted", "n_not_enough_info", "score")},
            "trace": s["trace"], **m.result()}


def graph_mermaid(graph) -> str:
    """Rapor için LangGraph'ın kendi çizdiği Mermaid şeması."""
    return graph.get_graph().draw_mermaid()
