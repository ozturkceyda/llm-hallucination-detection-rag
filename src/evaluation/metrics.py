"""Değerlendirme metrikleri.

Hepsi "halüsinasyon = pozitif sınıf" varsayar. Skorlar 0-1 arası "halüsinasyon olasılığı"dır.
"""
from __future__ import annotations

from typing import Callable, Sequence

import numpy as np
from scipy.stats import binomtest
from sklearn.metrics import average_precision_score, precision_recall_fscore_support, roc_auc_score


def binary_metrics(y_true: Sequence[int], y_pred: Sequence[int]) -> dict:
    """Evet/hayır kararları için Precision, Recall, F1 ve Accuracy (halüsinasyon = 1)."""
    p, r, f, _ = precision_recall_fscore_support(y_true, y_pred, average="binary", pos_label=1, zero_division=0)
    acc = float(np.mean(np.asarray(y_true) == np.asarray(y_pred)))
    return {"precision": float(p), "recall": float(r), "f1": float(f), "accuracy": acc}


def ranking_metrics(y_true: Sequence[int], scores: Sequence[float]) -> dict:
    """Eşikten bağımsız ayırt etme gücü. AUROC 0,5 = rastgele; AUPRC'nin rastgele değeri pozitif oranıdır."""
    if len(set(y_true)) < 2:
        return {"auroc": float("nan"), "auprc": float("nan")}
    return {"auroc": float(roc_auc_score(y_true, scores)), "auprc": float(average_precision_score(y_true, scores))}


def ece(y_true: Sequence[int], probs: Sequence[float], n_bins: int = 10) -> float:
    """Beklenen kalibrasyon hatası: skor %80 dediğinde gerçekten ~%80 mi halüsinasyon var?"""
    y, p = np.asarray(y_true, float), np.clip(np.asarray(probs, float), 0, 1)
    bins = np.minimum((p * n_bins).astype(int), n_bins - 1)
    total = 0.0
    for b in range(n_bins):
        m = bins == b
        if m.any():
            total += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(total)


def best_threshold(y_true: Sequence[int], scores: Sequence[float]) -> float:
    """F1'i en yüksek yapan eşik. Yalnızca geliştirme (dev) kümesinde seçilir, test'te seçilmez."""
    s = np.asarray(scores, float)
    cands = np.unique(s)
    best_t, best_f = 0.5, -1.0
    for t in cands:
        f = binary_metrics(y_true, (s >= t).astype(int))["f1"]
        if f > best_f:
            best_t, best_f = float(t), f
    return best_t


def span_f1(gold: Sequence[Sequence[tuple[int, int]]], pred: Sequence[Sequence[tuple[int, int]]]) -> dict:
    """Karakter düzeyinde aralık örtüşmesi (tüm cevaplar üzerinde mikro ortalama).

    Her cevap için işaretlenen karakter kümesi ile insanların işaretlediği karakter kümesi
    karşılaştırılır. RAGTruth makalesindeki "span-level" değerlendirmenin sadeleştirilmiş hali.
    """
    tp = fp = fn = 0
    for g, p in zip(gold, pred):
        gs = {i for s, e in g for i in range(s, e)}
        ps = {i for s, e in p for i in range(s, e)}
        tp += len(gs & ps)
        fp += len(ps - gs)
        fn += len(gs - ps)
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return {"span_precision": prec, "span_recall": rec, "span_f1": f}


def bootstrap_ci(
    fn: Callable[[np.ndarray, np.ndarray], float],
    y_true: Sequence[int],
    values: Sequence[float],
    n: int = 1000,
    alpha: float = 0.05,
    seed: int = 0,
) -> tuple[float, float]:
    """Örnekleri yerine koyarak yeniden seçip metriğin %95 güven aralığını verir."""
    y, v = np.asarray(y_true), np.asarray(values)
    rng = np.random.default_rng(seed)
    stats = []
    for _ in range(n):
        idx = rng.integers(0, len(y), len(y))
        if len(set(y[idx])) < 2:
            continue
        stats.append(fn(y[idx], v[idx]))
    lo, hi = np.quantile(stats, [alpha / 2, 1 - alpha / 2])
    return float(lo), float(hi)


def mcnemar(y_true: Sequence[int], pred_a: Sequence[int], pred_b: Sequence[int]) -> dict:
    """İki yöntemin aynı örneklerdeki doğru/yanlış farkı için kesin McNemar testi.

    b: A doğru, B yanlış; c: A yanlış, B doğru. p < 0,05 ise fark anlamlıdır.
    """
    y, a, bb = map(np.asarray, (y_true, pred_a, pred_b))
    ca, cb = a == y, bb == y
    b = int(np.sum(ca & ~cb))
    c = int(np.sum(~ca & cb))
    p = binomtest(b, b + c, 0.5).pvalue if b + c else 1.0
    return {"a_only_correct": b, "b_only_correct": c, "p_value": float(p)}
