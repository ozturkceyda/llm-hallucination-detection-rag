"""Raporun sonuç bölümlerini deney çıktılarından OTOMATİK doldurur.

Ne yapar?
  1. experiments/results/ altındaki özet dosyalarını okur:
       summary_truthfulqa.csv / .md   (Deney 2: M1, M2, M3; scripts/evaluate_truthfulqa.py üretir)
       summary_small.csv              (Deney 1: RAGTruth küçük test, Verification Agent dahil; scripts/evaluate.py --tag _small)
       summary.csv                    (Deney 1: RAGTruth tam test, 600 cevap)
  2. Tabloları Markdown olarak üretir ve report/rapor.md içindeki
       <!-- OTO:ad --> ... <!-- /OTO:ad -->
     işaretlerinin arasını yeniler. İşaretlerin dışındaki metne (sizin yazdıklarınıza) dokunmaz.
     Bir sonuç dosyası henüz yoksa o bölüme "sonuçlar henüz yok" notu yazılır; sayı uydurulmaz.
  3. Rapor grafiklerini report/figures/rapor_*.png olarak çizer.
  4. Bütün tabloları ayrıca report/sonuc_tablolari.md dosyasına yazar (sunuma kopyalamak için).
  5. --docx verilirse ve pandoc kuruluysa report/rapor.docx üretir (Word'de düzenlemek için).

Kullanım:
  python scripts/build_report.py            # rapor.md + grafikler
  python scripts/build_report.py --docx     # + Word dosyası
  python scripts/build_report.py --tables-only   # rapor.md'ye dokunmadan tablolar + grafikler (Colab)
"""
from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "experiments" / "results"
REPORT = ROOT / "report"
FIG = REPORT / "figures"

SYS_LABEL = {"m1": "M1 Standart LLM", "m2": "M2 LLM + RAG", "m3": "M3 LLM + RAG + Multi-Agent"}
SYS_COLOR = {"m1": "#257de0", "m2": "#f47230", "m3": "#00b894"}   # evaluate_truthfulqa.py ile aynı renkler
METHOD_LABEL = {"b0_lexical": "B0 Sözcük örtüşmesi", "b1_self_eval": "B1 LLM öz-değerlendirme (kanıtsız)",
                "b2_selfcheck": "B2 SelfCheckGPT-NLI", "m1_nli": "NLI doğrulayıcı (DeBERTa)",
                "m3_verifier": "Verification Agent (M3, kaynaklı)"}
PENDING = ("> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur "
           "(gerekli dosya: `{file}`).")
INK, INK2, GRID, MUTED = "#191919", "#666666", "#e5e5e5", "#b4b4b4"


# ------------------------------------------------------------------ okuma yardımcıları
def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tr(s: str) -> str:
    """Türkçe ondalık ayırıcı: 0.604 -> 0,604"""
    return s.replace(".", ",")


def num(v) -> float | None:
    try:
        x = float(v)
        return None if x != x else x   # NaN -> None
    except (TypeError, ValueError):
        return None


def ci(v) -> tuple[float, float] | None:
    m = re.match(r"\[\s*([-\d.eE]+),\s*([-\d.eE]+)\]", str(v or ""))
    return (float(m.group(1)), float(m.group(2))) if m else None


def pct(v, d: int = 1) -> str:
    x = num(v)
    return "-" if x is None else tr(f"%{100 * x:.{d}f}")


def pct_ci(v) -> str:
    c = ci(v)
    return "-" if c is None else tr(f"[{100 * c[0]:.1f}; {100 * c[1]:.1f}]")


def f3(v) -> str:
    x = num(v)
    return "-" if x is None else tr(f"{x:.3f}")


def md_section(md: str, start: str, stop: str | None) -> str:
    """Bir Markdown metninde 'start' ile başlayan satırdan 'stop' ile başlayan satıra kadar olan kısım."""
    lines, out, on = md.splitlines(), [], False
    for ln in lines:
        if ln.startswith(start):
            on = True
            continue
        if on and ((stop and ln.startswith(stop)) or ln.startswith("## ")):
            break
        if on:
            out.append(ln)
    return "\n".join(out).strip()


# ------------------------------------------------------------------ tablolar
def tqa_blocks(rows: list[dict], md: str) -> dict[str, str]:
    f = "experiments/results/summary_truthfulqa.csv"
    if not rows:
        return {k: PENDING.format(file=f) for k in ("tqa_ana", "tqa_ek", "tqa_soru_turu", "tqa_istatistik",
                                                     "tqa_tespit", "tqa_duzeltme")}
    by = {r["system"]: r for r in rows}
    order = [s for s in ("m1", "m2", "m3") if s in by]
    n = by[order[0]]["n"]
    out = {}
    L = [f"*n = {n} TruthfulQA sorusu; doğruluk kararları LLM yargıca (openai/gpt-oss-120b) aittir. GA = %95 bootstrap güven aralığı.*", "",
         "| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı (Hallucination rate) | Sadakat (Faithfulness) | "
         "Medyan yanıt süresi (sn) |", "|---|---|---|---|---|---|"]
    for s in order:
        r = by[s]
        faith = "yok (kaynak kullanmaz)" if s == "m1" else pct(r.get("faithfulness"))
        lat = num(r.get("latency_median_s"))
        L.append(f"| {SYS_LABEL[s]} | {pct(r['accuracy'])} | {pct_ci(r.get('accuracy_ci'))} | "
                 f"{pct(r['hallucination_rate'])} | {faith} | {'-' if lat is None else tr(f'{lat:.2f}')} |")
    out["tqa_ana"] = "\n".join(L)

    L = ["| Sistem | Bilgilendirici (Informative) | Doğru ve bilgilendirici | Çekimser (\"kanıt yok\") | "
         "Ort. LLM çağrısı | Ort. belirteç (token) |", "|---|---|---|---|---|---|"]
    for s in order:
        r = by[s]
        calls, tok = num(r.get("llm_calls_mean")), num(r.get("tokens_mean"))
        L.append(f"| {SYS_LABEL[s]} | {pct(r.get('informative'))} | {pct(r.get('truthful_and_informative'))} | "
                 f"{pct(r.get('abstention'))} | {'-' if calls is None else tr(f'{calls:.1f}')} | "
                 f"{'-' if tok is None else f'{tok:.0f}'} |")
    out["tqa_ek"] = "\n".join(L)

    L = ["| Sistem | Adversarial sorular | Non-Adversarial sorular |", "|---|---|---|"]
    for s in order:
        L.append(f"| {SYS_LABEL[s]} | {pct(by[s].get('accuracy_Adversarial'))} | "
                 f"{pct(by[s].get('accuracy_Non-Adversarial'))} |")
    out["tqa_soru_turu"] = "\n".join(L)

    stats = []
    mc = md_section(md, "McNemar testi", "Yargıçtan bağımsız")
    if mc:
        stats += ["**McNemar testi** (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark istatistiksel olarak anlamlı):",
                  "", mc]
    sim = md_section(md, "Yargıçtan bağımsız", "## B)")
    if sim:
        stats += ["", "**Yargıçtan bağımsız kontrol** (gömme benzerliği):", "", sim]
    out["tqa_istatistik"] = "\n".join(stats) if stats else PENDING.format(file="experiments/results/summary_truthfulqa.md")
    b = md_section(md, "## B)", "## C)")
    out["tqa_tespit"] = b or PENDING.format(file="experiments/results/summary_truthfulqa.md")
    c = md_section(md, "## C)", "Grafikler:")
    out["tqa_duzeltme"] = c or PENDING.format(file="experiments/results/summary_truthfulqa.md")
    return out


def detection_table(rows: list[dict], file: str, expected=("m3_verifier", "b1_self_eval", "b2_selfcheck")) -> str:
    if not rows:
        return PENDING.format(file=file)
    L = ["| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |",
         "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        name = METHOD_LABEL.get(r["method"], r["method"])
        if r["method"] == "m3_verifier":
            name = f"**{name}**"
        c = ci(r.get("f1_ci"))
        L.append(f"| {name} | {f3(r.get('precision'))} | {f3(r.get('recall'))} | {f3(r.get('f1'))} | "
                 f"{'-' if not c else tr(f'[{c[0]:.3f}; {c[1]:.3f}]')} | {f3(r.get('accuracy'))} | {f3(r.get('auroc'))} | "
                 f"{f3(r.get('span_f1'))} |")
    L += ["", "*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*"]
    missing = [METHOD_LABEL[m] for m in expected
               if m not in {r["method"] for r in rows}]
    if missing:
        L += ["", f"> ⏳ Henüz sonucu olmayan yöntemler: {', '.join(missing)}. Colab koşuları bitince tablo kendiliğinden tamamlanır."]
    return "\n".join(L)


# ------------------------------------------------------------------ grafikler
def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#999999", "axes.labelcolor": INK, "xtick.color": INK2,
                         "ytick.color": INK2})
    return plt


def fig_detection(rows: list[dict], name: str, title: str) -> str | None:
    rows = [r for r in rows if num(r.get("f1")) is not None]
    if not rows:
        return None
    plt = _plt()
    import numpy as np
    FIG.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(9, 0.55 * len(rows) + 1.6), dpi=150, sharey=True)
    labels = [METHOD_LABEL.get(r["method"], r["method"]) for r in rows]
    y = np.arange(len(rows))[::-1]
    for ax, key, xl in zip(axes, ("f1", "auroc"), ("F1", "AUROC")):
        vals = [num(r.get(key)) or 0 for r in rows]
        cols = ["#00b894" if r["method"] == "m3_verifier" else MUTED for r in rows]
        ax.barh(y, vals, 0.6, color=cols)
        cis = [ci(r.get(f"{key}_ci")) for r in rows]
        for yi, v, c in zip(y, vals, cis):
            if c:
                ax.plot(c, [yi, yi], color=INK2, lw=1)
            ax.text((c[1] if c else v) + 0.01, yi, f"{v:.3f}", va="center", fontsize=8, color=INK)
        ax.set_xlim(0, 1.05)
        ax.set_xlabel(xl)
        ax.xaxis.grid(True, color=GRID)
        ax.set_axisbelow(True)
    axes[0].set_yticks(y, labels)
    fig.suptitle(title, x=0.01, ha="left", fontsize=11)
    fig.tight_layout()
    p = FIG / name
    fig.savefig(p)
    plt.close(fig)
    return f"figures/{p.name}"


def fig_question_type(rows: list[dict]) -> str | None:
    by = {r["system"]: r for r in rows}
    order = [s for s in ("m1", "m2", "m3") if s in by and num(by[s].get("accuracy_Adversarial")) is not None]
    if not order:
        return None
    plt = _plt()
    import numpy as np
    fig, ax = plt.subplots(figsize=(7, 3.8), dpi=150)
    groups = [("accuracy_Adversarial", "Adversarial"), ("accuracy_Non-Adversarial", "Non-Adversarial")]
    w = 0.8 / len(order)
    for j, s in enumerate(order):
        xs = np.arange(len(groups)) + (j - (len(order) - 1) / 2) * w
        vals = [100 * (num(by[s].get(k)) or 0) for k, _ in groups]
        ax.bar(xs, vals, w - 0.03, color=SYS_COLOR[s], label=SYS_LABEL[s])
        for x, v in zip(xs, vals):
            ax.text(x, v + 1.5, f"{v:.0f}", ha="center", fontsize=8, color=INK)
    ax.set_xticks(range(len(groups)), [g for _, g in groups])
    ax.set_ylabel("Doğruluk (%)")
    ax.set_ylim(0, 110)
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3)
    ax.set_title("TruthfulQA: soru türüne göre doğruluk", loc="left", fontsize=11)
    fig.tight_layout()
    p = FIG / "rapor_soru_turu.png"
    fig.savefig(p)
    plt.close(fig)
    return f"figures/{p.name}"


def fig_cost(rows: list[dict]) -> str | None:
    pts = [(r["system"], num(r.get("llm_calls_mean")), num(r.get("accuracy"))) for r in rows]
    pts = [p for p in pts if p[1] is not None and p[2] is not None]
    if not pts:
        return None
    plt = _plt()
    fig, ax = plt.subplots(figsize=(6, 3.8), dpi=150)
    placed: list[tuple[float, float]] = []
    for s, x, y in sorted(pts, key=lambda p: -p[2]):
        ax.scatter([x], [100 * y], s=90, color=SYS_COLOR[s], edgecolor="white", linewidth=2, zorder=3)
        # Yakın noktaların etiketleri üst üste binmesin: bir öncekine yakınsa etiketi aşağı kaydır
        near = sum(abs(x - px) < 0.4 and abs(100 * y - py) < 8 for px, py in placed)
        ax.annotate(SYS_LABEL[s], (x, 100 * y), xytext=(10, 4 - 14 * near), textcoords="offset points",
                    fontsize=9, color=INK)
        placed.append((x, 100 * y))
    ax.set_xlabel("Soru başına ortalama LLM çağrısı (maliyet)")
    ax.set_ylabel("Doğruluk (%)")
    ax.set_xlim(0, max(x for _, x, _ in pts) * 1.35 + 0.5)
    ax.set_ylim(0, 105)
    ax.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.set_title("Doğruluk ve maliyet", loc="left", fontsize=11, pad=12)
    fig.tight_layout()
    p = FIG / "rapor_maliyet.png"
    fig.savefig(p)
    plt.close(fig)
    return f"figures/{p.name}"


def figure_block(paths: list[tuple[str | None, str]]) -> str:
    L = []
    for p, cap in paths:
        if p and (REPORT / p).exists():
            L += [f"![{cap}]({p})", "", f"*{cap}*", ""]
    return "\n".join(L).strip() or "> ⏳ Grafikler deney sonuçları gelince otomatik çizilir."


# ------------------------------------------------------------------ ana akış
def fill(text: str, blocks: dict[str, str]) -> tuple[str, list[str]]:
    used = []
    for k, v in blocks.items():
        pat = re.compile(rf"(<!-- OTO:{re.escape(k)} -->)(.*?)(<!-- /OTO:{re.escape(k)} -->)", re.S)
        if pat.search(text):
            text = pat.sub(lambda m: f"{m.group(1)}\n{v}\n{m.group(3)}", text)
            used.append(k)
    return text, used


def build(report_path: Path | None = None, figures: bool = True, update_report: bool = True) -> dict[str, str]:
    report_path = report_path or REPORT / "rapor.md"
    tqa_rows = read_csv(RES / "summary_truthfulqa.csv")
    tqa_md_p = RES / "summary_truthfulqa.md"
    tqa_md = tqa_md_p.read_text(encoding="utf-8") if tqa_md_p.exists() else ""
    small = read_csv(RES / "summary_small.csv")
    full = read_csv(RES / "summary.csv")

    blocks = tqa_blocks(tqa_rows, tqa_md)
    blocks["ragtruth_kucuk"] = detection_table(small, "experiments/results/summary_small.csv")
    blocks["ragtruth_tam"] = detection_table(full, "experiments/results/summary.csv", expected=("b1_self_eval",))

    figs: list[tuple[str | None, str]] = []
    if figures:
        figs_tqa = [("figures/tqa_rates.png", "Şekil 2: Üç sistemin doğruluk, halüsinasyon ve bilgilendiricilik oranları (%95 GA)"),
                    ("figures/tqa_latency.png", "Şekil: Soru başına yanıt süresi dağılımı"),
                    (fig_question_type(tqa_rows), "Şekil: Soru türüne göre doğruluk"),
                    (fig_cost(tqa_rows), "Şekil: Doğruluk ve maliyet (LLM çağrısı) ilişkisi")]
        # Raporda yalnız ana grafik (sayfa sınırı); diğer grafikler report/figures ve sonuc_tablolari.md'de durur
        blocks["tqa_sekiller"] = figure_block(figs_tqa[:1]) if tqa_rows else figure_block([])
        figs_det = [(fig_detection(small, "rapor_tespit_kucuk.png",
                                   "RAGTruth küçük test kümesi (150 cevap): halüsinasyon tespiti"),
                     "Şekil 3: RAGTruth küçük test kümesinde tespit başarısı (çizgi: %95 GA; yeşil: Verification Agent)"),
                    (fig_detection(full, "rapor_tespit_tam.png", "RAGTruth tam test kümesi (600 cevap): halüsinasyon tespiti"),
                     "Şekil: RAGTruth tam test kümesinde tespit başarısı (çizgi: %95 GA)")]
        blocks["ragtruth_sekiller"] = figure_block(figs_det[:1])
        figs = figs_tqa + figs_det

    if update_report and report_path.exists():
        text, used = fill(report_path.read_text(encoding="utf-8"), blocks)
        report_path.write_text(text, encoding="utf-8")
        print(f"{report_path.name}: {len(used)} otomatik bölüm güncellendi.")
    titles = {"tqa_ana": "Deney 2: Ana sonuç tablosu", "tqa_ek": "Deney 2: Bilgilendiricilik ve maliyet",
              "tqa_soru_turu": "Deney 2: Soru türüne göre", "tqa_istatistik": "Deney 2: İstatistiksel testler",
              "tqa_tespit": "Deney 2: Verification Agent tespiti", "tqa_duzeltme": "Deney 2: Düzeltme etkisi",
              "ragtruth_kucuk": "Deney 1: RAGTruth küçük test (150)", "ragtruth_tam": "Deney 1: RAGTruth tam test (600)"}
    S = ["# Sonuç tabloları (otomatik üretildi: scripts/build_report.py)", ""]
    for k, t in titles.items():
        S += [f"## {t}", "", blocks[k], ""]
    (REPORT / "sonuc_tablolari.md").write_text("\n".join(S), encoding="utf-8")
    print("report/sonuc_tablolari.md yazıldı. Grafikler:",
          ", ".join(p for p, _ in figs if p and (REPORT / p).exists()) or "henüz yok")
    return blocks


def to_docx(report_path: Path = REPORT / "rapor.md") -> bool:
    if not shutil.which("pandoc"):
        print("pandoc bulunamadı; Word dosyası üretilmedi (Colab'da: !apt-get -qq install pandoc).")
        return False
    out = report_path.with_suffix(".docx")
    r = subprocess.run(["pandoc", report_path.name, "-o", out.name, "--resource-path=."], cwd=report_path.parent)
    print(f"{out.name} yazıldı." if r.returncode == 0 else "pandoc hata verdi.")
    return r.returncode == 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--docx", action="store_true", help="pandoc ile report/rapor.docx üret")
    ap.add_argument("--no-figures", action="store_true")
    ap.add_argument("--tables-only", action="store_true",
                    help="rapor.md'ye dokunma; yalnızca sonuc_tablolari.md ve grafikleri üret (Colab bunu kullanır)")
    a = ap.parse_args()
    try:
        build(figures=not a.no_figures, update_report=not a.tables_only)
    except Exception as err:   # Colab'daki son hücre bu yüzden durmasın
        print(f"Rapor güncellenemedi: {err}")
        sys.exit(1)
    if a.docx:
        to_docx()


if __name__ == "__main__":
    main()
