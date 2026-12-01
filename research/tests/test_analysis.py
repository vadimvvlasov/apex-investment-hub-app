import numpy as np

from apexres import analysis as an


def grid():
    return [{"a": a, "cat": "x"} for a in (1, 2, 3, 4, 5)]


def test_neighbours_one_step_numeric_only():
    ps = grid() + [{"a": 3, "cat": "y"}]
    nb = an.neighbours(ps, ["a"])
    assert sorted(nb[2]) == [1, 3] and nb[0] == [1] and nb[5] == []  # categorical change is not a neighbour


def test_plateau_robust_and_isolated_peak_boundaries():
    ps = grid()
    nb = an.neighbours(ps, ["a"])
    vals = [0.9, 1.0, 0.95, 0.5, 0.4]  # best idx 1; neighbours 0 and 2 within 20 %
    folds = [[1, 1, 1, 1, -1]] * 5
    r = an.plateau(vals, [None] * 5, folds, nb, 4, 5)
    assert r["robust"][1] and r["isolated_peak"] is None and not r["robust"][4]
    spike = [0.1, 0.1, 1.0, 0.1, 0.1]  # lone spike
    r2 = an.plateau(spike, [None] * 5, folds, nb, 4, 5)
    assert r2["isolated_peak"] == 2 and not r2["robust"][2]
    bad_folds = [[1, -1, -1, 1, -1]] * 5  # sign unstable across folds
    assert an.plateau(vals, [None] * 5, bad_folds, nb, 4, 5)["isolated_peak"] == 1


def test_plateau_insufficient_sample_is_never_robust():
    ps = grid()
    nb = an.neighbours(ps, ["a"])
    r = an.plateau([np.nan] * 5, [None] * 5, [[1] * 5] * 5, nb, 4, 5)
    assert r["best"] is None and not any(r["robust"])


def test_instability_and_concentration_cutoffs():
    f = np.array([[1, 3, 2], [2, 2, 3], [3, 1, 1.0]])
    assert an.spearman([1, 2, 3], [1, 2, 3]) == 1.0
    assert an.instability(np.array([[1, 3], [2, 2], [3, 1.0]]))["unstable"] == [True]
    assert an.instability(f)["rho"][0] is not None
    assert an.concentrated(0.5) is False and an.concentrated(0.51) is True and an.concentrated(None) is None


def test_cost_sensitive_flag():
    assert an.cost_sensitive(1.0, -0.1) and an.cost_sensitive(1.0, 0.7) and not an.cost_sensitive(1.0, 0.85)
    assert an.cost_sensitive(None, 1.0)
