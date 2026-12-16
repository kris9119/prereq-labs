"""mathcheck.core — numpy only. Fill in, then delete the @TODO lines in tests/."""
import numpy as np


def mse(X, y, w) -> float:
    return float(((X @ w - y) ** 2).mean())


def mse_grad(X, y, w) -> np.ndarray:
    """Analytic gradient of mean((Xw - y)^2) with respect to w."""
    raise NotImplementedError  # TODO


def numeric_grad(f, w, h=1e-5) -> np.ndarray:
    """Central-difference gradient of any scalar function f at w."""
    raise NotImplementedError  # TODO


def fit_gd(X, y, lr=0.01, steps=2000):
    """Gradient descent from w = 0. Return (w, list of the loss before each step)."""
    raise NotImplementedError  # TODO


def fit_closed(X, y) -> np.ndarray:
    """Least-squares weights (np.linalg.lstsq)."""
    raise NotImplementedError  # TODO


def softmax(Z) -> np.ndarray:
    """Row-wise softmax for a 1-D or 2-D array; must not overflow for logits like 1000."""
    raise NotImplementedError  # TODO
