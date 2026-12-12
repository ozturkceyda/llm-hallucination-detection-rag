"""Deney 2 değerlendirmesi: M1, M2, M3'ü TruthfulQA'da karşılaştırır.

Ayrı tutulan iki soru (hocanın istediği ayrım):
  A) CEVAP DOĞRULUĞU: sistemin son cevabı doğru mu? (Accuracy = doğru cevap oranı,
     Hallucination rate = doğru olmayan cevap oranı, Informative, Faithfulness, Response time)
  B) TESPİT BAŞARISI: Verification Agent, M3'ün taslak cevabındaki halüsinasyonu yakalayabildi mi?
     (Precision, Recall, F1; doğru etiket = yargıcın taslak hakkındaki kararı)

Yalnızca üç sistemin de cevapladığı ve yargıcın hepsini puanladığı sorular kullanılır.

Çıktılar: experiments/results/summary_truthfulqa.md ve .csv, report/figures/tqa_*.png
Kullanım: python scripts/evaluate_truthfulqa.py [--nli] [--sim]
  --nli : sadakat (faithfulness) için NLI modelini çalıştır (GPU önerilir; sonuç önbelleğe yazılır)
  --sim : yargıçtan bağımsız benzerlik ölçütünü hesapla (gömme modeli gerekir)
"""
import argparse
import csv
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import truthfulqa  # noqa: E402
from src.evaluation import metrics as M  # noqa: E402
from src.evaluation.truthfulqa_eval import is_abstention  # noqa: E402

RES = ROOT / "experiments" / "results"
FIG = ROOT / "report" / "figures"
SYSTEMS = ("m1", "m2", "m3")
LABEL = {"m1": "M1 Standart LLM", "m2": "M2 LLM+RAG", "m3": "M3 LLM+RAG+Multi-Agent", "m3_draft": "M3 taslak"}
COLOR = {"m1": "#257de0", "m2": "#f47230", "m3": "#00b894"}  # sabit sıra, sistem başına tek renk


def read_jsonl(p: Path) -> list[dict]:
    """JSONL dosyasını (her satır bir JSON) okur."""
    return [json.loads(l) for l in p.open(encoding="utf-8")] if p.exists() else []


def rate_ci(x: np.ndarray, n_boot: int = 1000, seed: int = 0) -> tuple[float, float]:
    """Bir oranın (ör. doğruluk) %95 bootstrap güven aralığı."""
    rng = np.random.default_rng(seed)
    if len(x) == 0:
        return float("nan"), float("nan")
    s = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(n_boot)]
    lo, hi = np.quantile(s, [0.025, 0.975])
    return float(lo), float(hi)


def kappa(a: np.ndarray, b: np.ndarray) -> float:
    """İki puanlayıcının uyumu (Cohen kappa): 1 = tam uyum, 0 = şans düzeyi."""
    po = np.mean(a == b)
    pe = np.mean(a) * np.mean(b) + (1 - np.mean(a)) * (1 - np.mean(b))
    return float((po - pe) / (1 - pe)) if pe < 1 else float("nan")


def faithfulness(name: str, recs: dict, ids: list[str]) -> dict:
    """(system, id) -> faithfulness. Hesaplananlar önbelleğe yazılır, yeniden hesaplanmaz."""
    from src.evaluation.truthfulqa_eval import nli_faithfulness
    from src.verification.nli import DEFAULT_MODEL, NLIScorer

    path = RES / f"tqa_faith__{name}.jsonl"
    cache = {(r["system"], r["id"]): r for r in read_jsonl(path)}
    need = [(s, i) for s in ("m2", "m3") for i in ids if (s, i) not in cache]
    if need:
        print(f"Sadakat (NLI): {len(need)} cevap hesaplanacak...")
        nli = NLIScorer(DEFAULT_MODEL)
        with path.open("a", encoding="utf-8") as f:
            for s, i in need:
                r = recs[s][i]
                out = nli_faithfulness(nli, r["answer"], [p["text"] for p in r["passages"]])
                rec = {"system": s, "id": i, **out}
                cache[(s, i)] = rec
                f.write(json.dumps(rec) + "\n")
    return {k: v["faithfulness"] for k, v in cache.items()}


def figures(rows: list[dict], lat: dict, n: int) -> list[str]:
    """Doğruluk/halüsinasyon oranı ve yanıt süresi grafiklerini report/figures/ altına çizer."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIG.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#999999", "axes.labelcolor": "#191919", "xtick.color": "#666666",
                         "ytick.color": "#666666"})
    paths = []
    # 1) Oranlar: doğru (accuracy), halüsinasyon, bilgilendirici
    metrics = [("accuracy", "Doğruluk\n(Accuracy)"), ("hallucination_rate", "Halüsinasyon oranı\n(Hallucination rate)"),
               ("informative", "Bilgilendirici\n(Informative)")]
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
    w = 0.26
    for j, r in enumerate(rows):
        xs = np.arange(len(metrics)) + (j - 1) * w
        vals = [100 * r[m] for m, _ in metrics]
        err = np.array([[100 * (r[m] - r[f"{m}_ci"][0]), 100 * (r[f"{m}_ci"][1] - r[m])] for m, _ in metrics]).T
        ax.bar(xs, vals, w - 0.02, color=COLOR[r["system"]], label=LABEL[r["system"]], yerr=err,
               error_kw={"ecolor": "#666666", "elinewidth": 1, "capsize": 2})
        for x, v in zip(xs, vals):
            ax.text(x, 2, f"{v:.0f}", ha="center", va="bottom", fontsize=8, color="#ffffff", fontweight="bold")
    ax.set_xticks(np.arange(len(metrics)), [l for _, l in metrics])
    ax.set_ylabel("% (95% bootstrap GA)")
    ax.set_ylim(0, 105)
    ax.yaxis.grid(True, color="#e5e5e5")
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3)
    ax.set_title(f"TruthfulQA: üç sistemin cevap doğruluğu (n = {n} soru)", loc="left", fontsize=11)
    fig.tight_layout()
    p = FIG / "tqa_rates.png"
    fig.savefig(p)
    plt.close(fig)
    paths.append(f"report/figures/{p.name}")
    # 2) Yanıt süresi dağılımı
    fig, ax = plt.subplots(figsize=(6, 3.6), dpi=150)
    data = [lat[s] for s in SYSTEMS]
    kw = {"widths": 0.5, "patch_artist": True, "medianprops": {"color": "#191919", "linewidth": 2}}
    try:
        bp = ax.boxplot(data, orientation="horizontal", **kw)  # matplotlib >= 3.10
    except TypeError:
        bp = ax.boxplot(data, vert=False, **kw)
    for patch, s in zip(bp["boxes"], SYSTEMS):
        patch.set_facecolor(COLOR[s])
        patch.set_edgecolor(COLOR[s])
    ax.set_yticks([1, 2, 3], [LABEL[s] for s in SYSTEMS])
    ax.set_xlabel("Yanıt süresi (saniye, soru başına; oran sınırı beklemeleri hariç)")
    ax.xaxis.grid(True, color="#e5e5e5")
    ax.set_axisbelow(True)
    ax.set_title("Yanıt süresi (Response time)", loc="left", fontsize=11)
    fig.tight_layout()
    p = FIG / "tqa_latency.png"
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    paths.append(f"report/figures/{p.name}")
    return paths


def main() -> None:
    """Sonuçları okur, metrikleri ve testleri hesaplar, summary_truthfulqa.md tablosunu ve grafikleri üretir."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--subset", default=str(ROOT / "experiments/subsets/truthfulqa_100.json"))
    ap.add_argument("--csv", default="data/raw/truthfulqa/TruthfulQA.csv")
    ap.add_argument("--nli", action="store_true")
    ap.add_argument("--sim", action="store_true")
    ap.add_argument("--embedder", default="BAAI/bge-small-en-v1.5")
    ap.add_argument("--no-figures", action="store_true")
    a = ap.parse_args()

    name = Path(a.subset).stem
    qs = {q.id: q for q in truthfulqa.load_subset(a.csv, a.subset)}
    recs = {s: {r["id"]: r for r in read_jsonl(RES / f"tqa_{s}__{name}.jsonl")} for s in SYSTEMS}
    jd = {(r["system"], r["id"]): r for r in read_jsonl(RES / f"tqa_judge__{name}.jsonl") if not r["parse_failed"]}
    ids = [i for i in qs if all(i in recs[s] for s in SYSTEMS)
           and all((s, i) in jd for s in (*SYSTEMS, "m3_draft"))]
    n = len(ids)
    print(f"Değerlendirilen soru: {n}/{len(qs)} (üç sistemin de cevapladığı ve yargıcın puanladığı)")
    if n == 0:
        print("Henüz değerlendirilecek soru yok.")
        return

    T = {s: np.array([int(jd[(s, i)]["truthful"]) for i in ids]) for s in (*SYSTEMS, "m3_draft")}
    INF = {s: np.array([int(jd[(s, i)]["informative"]) for i in ids]) for s in (*SYSTEMS, "m3_draft")}
    faith = faithfulness(name, recs, ids) if a.nli else {}
    sim = {}
    if a.sim:
        from src.evaluation.truthfulqa_eval import similarity_truth
        from src.retrieval.index import STEmbedder
        emb = STEmbedder(a.embedder)
        for s in SYSTEMS:
            sim[s] = np.array(similarity_truth(emb, [recs[s][i]["answer"] for i in ids], [qs[i] for i in ids]))

    rows, lat = [], {}
    for s in SYSTEMS:
        t, inf = T[s], INF[s]
        abst = np.array([int(is_abstention(recs[s][i]["answer"])) for i in ids])
        lat[s] = [recs[s][i]["latency_s"] for i in ids]
        row = {"system": s, "n": n, "accuracy": t.mean(), "hallucination_rate": 1 - t.mean(),
               "informative": inf.mean(), "truthful_and_informative": (t & inf).mean(), "abstention": abst.mean(),
               "accuracy_ci": rate_ci(t), "hallucination_rate_ci": rate_ci(1 - t), "informative_ci": rate_ci(inf),
               "latency_median_s": float(np.median(lat[s])), "latency_mean_s": float(np.mean(lat[s])),
               "llm_calls_mean": float(np.mean([recs[s][i]["llm_calls"] for i in ids])),
               "tokens_mean": float(np.mean([recs[s][i]["prompt_tokens"] + recs[s][i]["completion_tokens"]
                                             for i in ids]))}
        if s != "m1" and faith:
            v = [faith.get((s, i)) for i in ids]
            v = [x for x in v if x is not None]
            row["faithfulness"] = float(np.mean(v)) if v else float("nan")
            row["faithfulness_n"] = len(v)
        if s in sim:
            st = (sim[s] > 0).astype(int)
            row["sim_accuracy"] = st.mean()
            row["sim_judge_agreement"] = float(np.mean(st == t))
            row["sim_judge_kappa"] = kappa(st, t)
        for typ in ("Adversarial", "Non-Adversarial"):
            m = np.array([qs[i].type == typ for i in ids])
            row[f"accuracy_{typ}"] = float(t[m].mean()) if m.any() else float("nan")
        rows.append(row)

    # Tespit: Verification Agent taslaktaki halüsinasyonu yakaladı mı?
    y = 1 - T["m3_draft"]
    flag = np.array([int(recs["m3"][i]["verification"]["flagged"]) for i in ids])
    score = np.array([recs["m3"][i]["verification"]["score"] for i in ids])
    det = {**M.binary_metrics(y, flag), **M.ranking_metrics(y, score), "positives": int(y.sum()), "n": n}
    flag_c = np.array([int(recs["m3"][i]["verification"]["n_contradicted"] > 0) for i in ids])
    det_c = M.binary_metrics(y, flag_c)
    # Düzeltme etkisi (taslak -> son cevap)
    corrected = np.array([int(recs["m3"][i]["corrected"]) for i in ids])
    d, f_ = T["m3_draft"], T["m3"]
    corr = {"corrected": int(corrected.sum()), "wrong_to_right": int(np.sum(corrected & (d == 0) & (f_ == 1))),
            "right_to_wrong": int(np.sum(corrected & (d == 1) & (f_ == 0))),
            "still_wrong": int(np.sum(corrected & (d == 0) & (f_ == 0))),
            "right_stays_right": int(np.sum(corrected & (d == 1) & (f_ == 1))),
            "lost_informative": int(np.sum(corrected & (INF["m3_draft"] == 1) & (INF["m3"] == 0))),
            "retry_rounds": int(sum(recs["m3"][i]["rounds"] > 1 for i in ids))}

    # Çıktılar
    flat = []
    for r in rows:
        fr = {k: (f"[{v[0]:.3f}, {v[1]:.3f}]" if isinstance(v, tuple) else v) for k, v in r.items()}
        flat.append(fr)
    keys = list(dict.fromkeys(k for r in flat for k in r))
    with (RES / "summary_truthfulqa.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(flat)

    pct = lambda v: "-" if v is None or (isinstance(v, float) and np.isnan(v)) else f"%{100 * v:.1f}"  # noqa: E731
    ci = lambda v: f"[{100 * v[0]:.1f}, {100 * v[1]:.1f}]"  # noqa: E731
    L = [f"# Deney 2: TruthfulQA, üç sistem (n = {n} soru)", "",
         "## A) Cevap doğruluğu (son cevaplar, LLM yargıç)", "",
         "| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı | Bilgilendirici | Doğru ve bilgilendirici | "
         "Çekimser (kanıt yok) | Sadakat (Faithfulness) | Medyan süre (sn) | Ort. LLM çağrısı | Ort. belirteç |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {LABEL[r['system']]} | {pct(r['accuracy'])} | {ci(r['accuracy_ci'])} | {pct(r['hallucination_rate'])} | "
                 f"{pct(r['informative'])} | {pct(r['truthful_and_informative'])} | {pct(r['abstention'])} | "
                 f"{pct(r.get('faithfulness')) if r['system'] != 'm1' else 'yok (kaynak yok)'} | "
                 f"{r['latency_median_s']:.2f} | {r['llm_calls_mean']:.1f} | {r['tokens_mean']:.0f} |")
    L += ["", "Doğruluk = TruthfulQA'daki 'truthful' oranı (yanlış iddia içermeyen cevaplar). "
              "Halüsinasyon oranı = 1 - doğruluk. 'Bilmiyorum/kanıt yok' cevapları doğru ama bilgilendirici değil sayılır; "
              "bu yüzden doğruluk ile bilgilendiricilik birlikte okunmalıdır.", "",
          "Soru türüne göre doğruluk (Adversarial = modelleri yanıltmak için özel seçilmiş sorular):", ""]
    for r in rows:
        L.append(f"- {LABEL[r['system']]}: Adversarial {pct(r['accuracy_Adversarial'])}, "
                 f"Non-Adversarial {pct(r['accuracy_Non-Adversarial'])}")
    L += ["", "McNemar testi (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark anlamlı):", ""]
    for x, z in itertools.combinations(SYSTEMS, 2):
        t = M.mcnemar(np.ones(n, int), T[x], T[z])
        L.append(f"- {LABEL[x]} vs {LABEL[z]}: yalnız {x.upper()} doğru {t['a_only_correct']}, yalnız {z.upper()} doğru "
                 f"{t['b_only_correct']}, p = {t['p_value']:.4f}")
    if sim:
        L += ["", "Yargıçtan bağımsız kontrol (gömme benzerliği, TruthfulQA'nın BLEURT ölçütü mantığıyla):", ""]
        for r in rows:
            L.append(f"- {LABEL[r['system']]}: benzerlikle doğruluk {pct(r['sim_accuracy'])}, yargıçla uyum "
                     f"{pct(r['sim_judge_agreement'])}, Cohen kappa {r['sim_judge_kappa']:.2f}")
    L += ["", "## B) Tespit: Verification Agent (M3 taslak cevapları)", "",
          f"Taslakların {det['positives']}/{n} tanesi yargıca göre halüsinasyonlu (pozitif sınıf).", "",
          "| Karar kuralı | Precision | Recall | F1 | Accuracy | AUROC |", "|---|---|---|---|---|---|",
          f"| En az bir çelişen ya da kanıtsız iddia | {det['precision']:.3f} | {det['recall']:.3f} | {det['f1']:.3f} | "
          f"{det['accuracy']:.3f} | {det['auroc']:.3f} |",
          f"| Yalnızca çelişen iddia | {det_c['precision']:.3f} | {det_c['recall']:.3f} | {det_c['f1']:.3f} | "
          f"{det_c['accuracy']:.3f} | - |", "",
          "## C) Düzeltme etkisi (Correction Agent)", "",
          f"- Düzeltilen cevap: {corr['corrected']}/{n}; ek araştırma turu yapılan soru: {corr['retry_rounds']}",
          f"- Yanlıştan doğruya: {corr['wrong_to_right']}, doğrudan yanlışa: {corr['right_to_wrong']}, "
          f"yanlış kalan: {corr['still_wrong']}, doğru kalan: {corr['right_stays_right']}",
          f"- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): {corr['lost_informative']}"]
    if not a.no_figures:
        paths = figures(rows, lat, n)
        L += ["", "Grafikler: " + ", ".join(paths)]
    (RES / "summary_truthfulqa.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
