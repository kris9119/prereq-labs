import pytest
import torch
from torch.utils.data import DataLoader

from tinytorch.core import SlaNet, evaluate, load, save, train
from tinytorch.data import make_data

TODO = pytest.mark.skip(reason="remove this line once core.py is done")


def loaders():
    tr, va = make_data()
    return DataLoader(tr, batch_size=64, shuffle=True), DataLoader(va, batch_size=256)


@TODO
def test_output_shape():
    assert SlaNet()(torch.randn(5, 4)).shape == (5,)


@TODO
def test_loss_falls():
    torch.manual_seed(0); tr, _ = loaders()
    hist = train(SlaNet(), tr, epochs=10)
    assert len(hist) == 10 and hist[-1] < hist[0] * 0.7


@TODO
def test_validation_accuracy():
    torch.manual_seed(0); tr, va = loaders(); m = SlaNet()
    train(m, tr, epochs=20)
    assert evaluate(m, va) >= 0.85


@TODO
def test_save_load_round_trip(tmp_path):
    m = SlaNet(); save(m, tmp_path / "m.pt"); m2 = load(tmp_path / "m.pt"); m.eval()
    x = torch.randn(7, 4)
    assert torch.equal(m(x), m2(x))


@TODO
def test_same_seed_same_result():
    out = []
    for _ in range(2):
        torch.manual_seed(42); tr, _ = loaders()
        out.append(train(SlaNet(), tr, epochs=3)[-1])
    assert out[0] == out[1]
