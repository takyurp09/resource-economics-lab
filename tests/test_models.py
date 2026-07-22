import numpy as np
import pytest

from resource_economics_lab.models import (
    faustmann_value,
    fishery_path,
    hotelling_path,
    logistic_growth,
    scarcity_allocation,
)


def test_hotelling_growth_rate():
    path = hotelling_path(10, 0.05, 4)
    assert np.allclose(path[1:] / path[:-1], 1.05)


def test_logistic_growth_peaks_at_half_capacity():
    stocks = np.linspace(0, 100, 101)
    assert stocks[np.argmax(logistic_growth(stocks, 0.4, 100))] == 50


def test_fishery_never_negative():
    assert np.all(fishery_path(40, 0.9, 0.2, 100, 20) >= 0)


def test_faustmann_value_matches_formula():
    expected = (1000 * np.exp(-0.04 * 30) - 100) / (1 - np.exp(-0.04 * 30))
    assert faustmann_value(1000, 100, 0.04, 30) == pytest.approx(expected)


def test_water_allocation_equalizes_marginal_values():
    q, rent = scarcity_allocation([20, 15], [1, 0.5], 15)
    assert np.allclose([20 - q[0], 15 - 0.5 * q[1]], rent)
    assert q.sum() == pytest.approx(15)

