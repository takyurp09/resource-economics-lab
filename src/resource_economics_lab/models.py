"""Transparent benchmark models used throughout the course.

The functions favor inspectable equations over black-box optimization. They are
small enough for students to derive by hand and stable enough for automated tests.
"""

from __future__ import annotations

import numpy as np


def hotelling_path(initial_rent: float, discount_rate: float, periods: int) -> np.ndarray:
    """Return the discrete-time scarcity-rent path, lambda_t=lambda_0(1+r)^t."""
    if initial_rent < 0 or discount_rate <= -1 or periods < 1:
        raise ValueError("Require nonnegative rent, rate above -1, and positive periods.")
    return initial_rent * (1 + discount_rate) ** np.arange(periods)


def logistic_growth(stock: np.ndarray | float, growth_rate: float, capacity: float):
    """Return biological growth F(S)=delta*S*(1-S/K)."""
    if growth_rate < 0 or capacity <= 0:
        raise ValueError("Growth must be nonnegative and capacity must be positive.")
    stock = np.asarray(stock, dtype=float)
    return growth_rate * stock * (1 - stock / capacity)


def fishery_path(
    initial_stock: float,
    harvest_rate: float,
    growth_rate: float,
    capacity: float,
    periods: int,
) -> np.ndarray:
    """Simulate a logistic stock with proportional harvest H_t=h*S_t."""
    if not 0 <= harvest_rate <= 1 or periods < 1:
        raise ValueError("Harvest rate must be in [0,1] and periods positive.")
    path = np.empty(periods + 1)
    path[0] = initial_stock
    for t in range(periods):
        growth = logistic_growth(path[t], growth_rate, capacity)
        path[t + 1] = max(0.0, path[t] + growth - harvest_rate * path[t])
    return path


def faustmann_value(
    timber_revenue: float,
    regeneration_cost: float,
    discount_rate: float,
    rotation_age: float,
) -> float:
    """Return land expectation value for identical infinite rotations."""
    if discount_rate <= 0 or rotation_age <= 0:
        raise ValueError("Discount rate and rotation age must be positive.")
    discount = np.exp(-discount_rate * rotation_age)
    return (timber_revenue * discount - regeneration_cost) / (1 - discount)


def scarcity_allocation(demand_intercepts, slopes, capacity: float):
    """Allocate water efficiently across linear inverse demands a_i-b_i*q_i.

    Returns quantities and the common scarcity rent. The implementation solves
    the interior allocation and raises when parameters imply a corner solution.
    """
    a = np.asarray(demand_intercepts, dtype=float)
    b = np.asarray(slopes, dtype=float)
    if len(a) != len(b) or np.any(b <= 0) or capacity < 0:
        raise ValueError("Intercepts/slopes must align; slopes positive; capacity nonnegative.")
    rent = (np.sum(a / b) - capacity) / np.sum(1 / b)
    quantities = (a - rent) / b
    if np.any(quantities < 0):
        raise ValueError("Parameters imply a corner solution; use an active-set method.")
    return quantities, float(rent)

