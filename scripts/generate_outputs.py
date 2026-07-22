"""Generate publication-quality benchmark figures and a descriptive scorecard."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from resource_economics_lab import faustmann_value, hotelling_path, logistic_growth

ROOT = Path(__file__).parents[1]
FIG = ROOT / "figures"
TAB = ROOT / "tables"
FIG.mkdir(exist_ok=True)
TAB.mkdir(exist_ok=True)

COLORS = {"pine": "#183f32", "copper": "#b45f36", "river": "#36778a", "moss": "#76906b"}
plt.rcParams.update({"figure.dpi": 160, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})


def save(name):
    plt.tight_layout()
    plt.savefig(FIG / name, bbox_inches="tight", facecolor="white")
    plt.close()


def main():
    years = np.arange(30)
    for rate, color in zip([0.02, 0.05, 0.10], COLORS.values()):
        plt.plot(years, hotelling_path(10, rate, len(years)), label=f"r = {rate:.0%}", color=color)
    plt.xlabel("Period")
    plt.ylabel("Scarcity rent index")
    plt.title("Hotelling scarcity-rent paths")
    plt.legend(frameon=False)
    save("hotelling_paths.png")

    stock = np.linspace(0, 100, 300)
    plt.plot(stock, logistic_growth(stock, 0.4, 100), color=COLORS["river"], lw=2)
    plt.axvline(50, color=COLORS["copper"], ls="--", label="MSY stock")
    plt.xlabel("Fish stock")
    plt.ylabel("Natural growth / sustainable harvest")
    plt.title("Logistic fishery growth")
    plt.legend(frameon=False)
    save("fishery_growth.png")

    ages = np.arange(5, 81)
    revenue = 2200 * (1 - np.exp(-0.045 * ages)) ** 2
    for rate, color in zip([0.02, 0.04, 0.08], [COLORS["river"], COLORS["pine"], COLORS["copper"]]):
        values = [faustmann_value(v, 150, rate, age) for v, age in zip(revenue, ages)]
        plt.plot(ages, values, label=f"r = {rate:.0%}", color=color)
    plt.xlabel("Rotation age")
    plt.ylabel("Land expectation value")
    plt.title("Faustmann rotation and discounting")
    plt.legend(frameon=False)
    save("faustmann_rotation.png")

    panel = pd.read_csv(ROOT / "data/real/world_bank_resource_panel.csv")
    latest = (panel.dropna(subset=["natural_resource_rents_gdp", "adjusted_net_savings_gni"])
              .sort_values("year").groupby("iso3").tail(1).copy())
    latest[["iso3", "country", "year", "natural_resource_rents_gdp", "adjusted_net_savings_gni", "forest_share"]].to_csv(TAB / "resource_sustainability_scorecard.csv", index=False)
    plt.scatter(latest["natural_resource_rents_gdp"], latest["adjusted_net_savings_gni"], s=55, color=COLORS["pine"])
    for row in latest.itertuples():
        plt.annotate(row.iso3, (row.natural_resource_rents_gdp, row.adjusted_net_savings_gni), xytext=(4, 4), textcoords="offset points")
    plt.axhline(0, color="black", lw=0.8)
    plt.xlabel("Natural-resource rents (% of GDP)")
    plt.ylabel("Adjusted net savings (% of GNI)")
    plt.title("Resource dependence and adjusted saving")
    plt.figtext(0.01, -0.02, "Latest jointly observed year by country; descriptive, not causal. Source: World Bank API.", fontsize=8)
    save("resource_sustainability.png")
    print("Generated 4 figures and 1 scorecard.")


if __name__ == "__main__":
    main()
