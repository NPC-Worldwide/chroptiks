import os

import matplotlib
import numpy as np
import pytest

matplotlib.use("Agg")

from chroptiks import plotting_utils
from chroptiks.plotting_utils import (
    bar,
    figure_check,
    hist1d,
    hist2d,
    p3d,
    scat,
    set_aesthetics,
)
from chroptiks.style import _find_matplotlibrc, apply_chroptiks_style


def test_matplotlibrc_is_bundled():
    path = _find_matplotlibrc()
    assert os.path.isfile(path)


def test_style_applies_on_import():
    import matplotlib as mpl

    assert "serif" in mpl.rcParams["font.family"]


def test_figure_check_creates_fig_and_ax():
    fig, ax = figure_check()
    assert fig is not None
    assert ax is not None


def test_set_aesthetics_ylim_is_applied():
    fig, ax = figure_check()
    _, ax2 = set_aesthetics(fig=fig, ax=ax, makefigax=False, ylim=[0, 10])
    assert ax2.get_ylim() == pytest.approx((0, 10), rel=1e-6)


def test_hist1d_returns_fig_ax():
    x = np.random.randn(500)
    out = hist1d.plot(x, range=(-3, 3), bins=20, xlabel="X", ylabel="Counts")
    assert "fig" in out and "ax" in out
    assert out["fig"] is not None
    assert out["ax"] is not None


def test_hist2d_returns_fig_ax():
    x = np.random.randn(500)
    y = x + np.random.randn(500) * 0.3
    out = hist2d.plot(x, y, nx=20, ny=20, xlabel="X", ylabel="Y")
    assert "fig" in out and "ax" in out
    assert out["fig"] is not None
    assert out["ax"] is not None


def test_scatter_returns_fig_ax():
    x = np.random.randn(100)
    y = x + np.random.randn(100) * 0.3
    out = scat.plot(x, y, xlabel="X", ylabel="Y")
    assert "fig" in out and "ax" in out
    assert out["fig"] is not None
    assert out["ax"] is not None


def test_scatter_with_ccode():
    x = np.random.randn(100)
    y = x + np.random.randn(100) * 0.3
    z = np.random.randn(100)
    out = scat.plot(x, y, ccode=z, color=None, edgecolor=None, xlabel="X", ylabel="Y")
    assert "fig" in out and "ax" in out


def test_bar_returns_fig_ax():
    x = np.arange(5)
    h = np.random.rand(5)
    out = bar.plot(x, h, xlabel="X", ylabel="Y")
    assert "fig" in out and "ax" in out
    assert out["fig"] is not None
    assert out["ax"] is not None


def test_plot3d_returns_fig_ax():
    x = np.random.randn(50)
    y = np.random.randn(50)
    z = np.random.randn(50)
    out = p3d.plot(x, y, z)
    assert "fig" in out and "ax" in out
    assert out["fig"] is not None
    assert out["ax"] is not None
