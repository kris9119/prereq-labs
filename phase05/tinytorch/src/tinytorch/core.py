"""tinytorch.core — fill in, then delete the @TODO lines in tests/."""
import torch
from torch import nn


class SlaNet(nn.Module):
    """4 → 32 → 32 → 1 MLP with ReLU; forward returns (N,) logits."""
    def __init__(self, n_in=4, h=32):
        super().__init__()
        raise NotImplementedError  # TODO

    def forward(self, x):
        raise NotImplementedError  # TODO


def train(model, dl, epochs=20, lr=1e-2) -> list[float]:
    """Adam + BCEWithLogitsLoss. Return the mean training loss of each epoch."""
    raise NotImplementedError  # TODO


def evaluate(model, dl) -> float:
    """Accuracy on dl (no gradients, eval mode)."""
    raise NotImplementedError  # TODO


def save(model, path) -> None:
    raise NotImplementedError  # TODO


def load(path, **kw) -> nn.Module:
    raise NotImplementedError  # TODO
