"""Synthetic SLA data — provided, not a TODO."""
import torch
from torch.utils.data import TensorDataset


def make_data(n=4000, seed=0):
    """Features: log rows, concurrency, cache-hit rate, hour (standardised). Label 1 = missed the SLA."""
    g = torch.Generator().manual_seed(seed)
    rows = torch.randn(n, generator=g) * 0.8 + 11
    conc = torch.randint(1, 65, (n,), generator=g).float()
    cache = torch.rand(n, generator=g)
    hour = torch.randint(0, 24, (n,), generator=g).float()
    busy = ((hour >= 9) & (hour <= 17)).float()
    score = 1.2 * (rows - 11) + 0.05 * (conc - 32) - 3 * (cache - 0.5) + 1.0 * busy - 0.5
    y = (score + 0.4 * torch.randn(n, generator=g) > 0).long()
    X = torch.stack([rows, conc, cache, hour], 1)
    X = (X - X.mean(0)) / X.std(0)
    k = int(n * 0.8)
    return TensorDataset(X[:k], y[:k]), TensorDataset(X[k:], y[k:])
