import numpy as np
import pytest

from mathcheck.core import fit_closed, fit_gd, mse, mse_grad, numeric_grad, softmax

TODO = pytest.mark.skip(reason="remove this line once core.py is done")


def data(seed=0):
    rng = np.random.default_rng(seed)
    x = rng.uniform(0, 1, (200, 2))
    X = np.column_stack([x, np.ones(200)])
    y = X @ np.array([3.0, -2.0, 7.0]) + rng.normal(0, 0.1, 200)
    return X, y


@TODO
def test_gradient_check():
    X, y = data(); w = np.array([0.5, 0.5, 0.5])
    assert np.allclose(mse_grad(X, y, w), numeric_grad(lambda v: mse(X, y, v), w), atol=1e-6)


@TODO
def test_gd_matches_closed_form():
    X, y = data()
    w, _ = fit_gd(X, y, lr=0.5, steps=5000)
    assert np.allclose(w, fit_closed(X, y), atol=1e-2)


@TODO
def test_loss_never_rises_with_good_lr():
    X, y = data()
    _, hist = fit_gd(X, y, lr=0.1, steps=300)
    assert all(b <= a + 1e-12 for a, b in zip(hist, hist[1:])) and hist[-1] < hist[0] / 10


@TODO
def test_softmax_rows_sum_to_one():
    p = softmax(np.array([[1.0, 2.0, 3.0], [0.0, 0.0, 0.0]]))
    assert p.shape == (2, 3) and np.allclose(p.sum(axis=1), 1)


@TODO
def test_softmax_no_overflow():
    p = softmax(np.array([1000.0, 1001.0]))
    assert np.isfinite(p).all() and np.allclose(p.ravel(), [0.2689, 0.7311], atol=1e-4)
