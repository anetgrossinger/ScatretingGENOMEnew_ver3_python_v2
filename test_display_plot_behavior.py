import sys
import types

import numpy as np

from fields.displayFieldData import _parse_details, _slice_plot, _sphere_circle_specs


class _FakeImage:
    def __init__(self):
        self.clim = None

    def set_clim(self, vmin, vmax):
        self.clim = (vmin, vmax)


class _FakeAxis:
    def __init__(self):
        self.patches = []

    def imshow(self, *args, **kwargs):
        return _FakeImage()

    def add_patch(self, patch):
        self.patches.append(patch)

    def set_title(self, *args, **kwargs):
        pass

    def set_xlabel(self, *args, **kwargs):
        pass

    def set_ylabel(self, *args, **kwargs):
        pass


class _FakeFig:
    def __init__(self, calls):
        self.calls = calls

    def colorbar(self, *args, **kwargs):
        pass

    def suptitle(self, *args, **kwargs):
        pass

    def savefig(self, path, **kwargs):
        self.calls.append(("savefig", str(path), kwargs))


def _install_fake_matplotlib(monkeypatch):
    calls = []

    matplotlib = types.ModuleType("matplotlib")
    matplotlib.use = lambda backend: calls.append(("use", backend))

    pyplot = types.ModuleType("matplotlib.pyplot")

    def subplots(*args, **kwargs):
        axes = [_FakeAxis(), _FakeAxis(), _FakeAxis()]
        calls.append(("subplots", args, kwargs, axes))
        return _FakeFig(calls), axes

    class FakeCircle:
        def __init__(self, xy, radius, **kwargs):
            self.xy = xy
            self.radius = radius
            self.kwargs = kwargs

    pyplot.subplots = subplots
    pyplot.Circle = FakeCircle
    pyplot.show = lambda: calls.append(("show",))
    pyplot.close = lambda fig: calls.append(("close", fig))

    monkeypatch.setitem(sys.modules, "matplotlib", matplotlib)
    monkeypatch.setitem(sys.modules, "matplotlib.pyplot", pyplot)
    return calls


def _sample_fields():
    x = np.linspace(-1.0, 1.0, 3)
    f = np.ones((3, 3, 3), dtype=float)
    return f, f, f, x


def test_slice_plot_shows_interactively_without_saving_when_save_is_false(monkeypatch, tmp_path):
    calls = _install_fake_matplotlib(monkeypatch)
    f1, f2, f3, x = _sample_fields()

    result = _slice_plot(
        f1,
        f2,
        f3,
        x,
        1,
        1,
        1,
        None,
        "test_plot",
        "Re",
        save=False,
        show=True,
        save_path=tmp_path / "plot.png",
    )

    assert result is None
    assert ("show",) in calls
    assert not any(call[0] == "savefig" for call in calls)


def test_slice_plot_saves_png_when_save_is_true(monkeypatch, tmp_path):
    calls = _install_fake_matplotlib(monkeypatch)
    f1, f2, f3, x = _sample_fields()
    save_path = tmp_path / "plot.png"

    result = _slice_plot(
        f1,
        f2,
        f3,
        x,
        1,
        1,
        1,
        None,
        "test_plot",
        "Re",
        save=True,
        show=True,
        save_path=save_path,
    )

    assert result == str(save_path)
    assert ("show",) in calls
    assert any(call[0] == "savefig" and call[1] == str(save_path) for call in calls)


def test_slice_plot_draws_black_sphere_circle_on_each_component_axis(monkeypatch, tmp_path):
    calls = _install_fake_matplotlib(monkeypatch)
    f1, f2, f3, x = _sample_fields()

    _slice_plot(
        f1,
        f2,
        f3,
        x,
        1,
        1,
        1,
        None,
        "test_plot",
        "Re",
        save=False,
        show=False,
        save_path=tmp_path / "plot.png",
        sphere_centers=[(0.0, 0.0, 0.0)],
        sphere_radius=0.5,
    )

    axes = next(call[3] for call in calls if call[0] == "subplots")
    assert all(len(axis.patches) == 1 for axis in axes)
    assert all(axis.patches[0].xy == (0.0, 0.0) for axis in axes)
    assert all(axis.patches[0].radius == 0.5 for axis in axes)
    assert all(axis.patches[0].kwargs["color"] == "black" for axis in axes)


def test_sphere_circle_specs_can_draw_true_xy_cross_sections():
    centers = [(1.0e-6, 1.0e-6, 1.0e-6), (-1.0e-6, -1.0e-6, -1.0e-6)]
    specs = _sphere_circle_specs(centers, sphere_radius=1.25e-6, z_slice=0.0, projection=False)

    expected_radius = np.sqrt((1.25e-6) ** 2 - (1.0e-6) ** 2)
    assert len(specs) == 2
    assert np.isclose(specs[0][2], expected_radius)
    assert np.isclose(specs[1][2], expected_radius)


def test_parse_details_uses_saved_max_orders_when_present():
    details = (
        "GENPW_n=5_l=10_maxN=25_maxL=50_r=2e-06_k=9.92604e+06"
        "_bgEps=1_sphrEps=2.25+i0_grid=50_range=-1,1_d=0"
        "_direction=(0,0,1)_position=(0,0,0)_Real"
    )

    info = _parse_details(details, "GENPW")

    assert info["n"] == 5
    assert info["l"] == 10
    assert info["maxN"] == 25
    assert info["maxL"] == 50
