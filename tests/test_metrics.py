import math

from src.evaluation import metrics as M


def test_binary_metrics():
    r = M.binary_metrics([1, 1, 0, 0], [1, 0, 1, 0])
    assert r["precision"] == 0.5 and r["recall"] == 0.5 and r["f1"] == 0.5 and r["accuracy"] == 0.5


def test_ranking_perfect_and_degenerate():
    assert M.ranking_metrics([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9])["auroc"] == 1.0
    assert math.isnan(M.ranking_metrics([1, 1], [0.1, 0.2])["auroc"])


def test_ece_perfectly_calibrated_is_zero():
    assert M.ece([0, 1], [0.0, 1.0]) == 0.0
    assert abs(M.ece([0, 0], [0.9, 0.9]) - 0.9) < 1e-9


def test_best_threshold_separates():
    assert M.best_threshold([0, 0, 1, 1], [0.1, 0.3, 0.6, 0.9]) == 0.6


def test_span_f1():
    r = M.span_f1([[(0, 10)]], [[(5, 15)]])
    assert r["span_precision"] == 0.5 and r["span_recall"] == 0.5 and r["span_f1"] == 0.5
    assert M.span_f1([[]], [[]])["span_f1"] == 0.0


def test_mcnemar_counts():
    t = M.mcnemar([1, 1, 1, 0], [1, 1, 0, 0], [0, 0, 1, 0])
    assert t["a_only_correct"] == 2 and t["b_only_correct"] == 1 and 0 < t["p_value"] <= 1


def test_bootstrap_ci_contains_point():
    y = [0, 1] * 50
    lo, hi = M.bootstrap_ci(lambda a, b: M.binary_metrics(a, b)["f1"], y, y, n=200)
    assert lo == hi == 1.0
