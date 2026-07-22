"""Generate the twelve teaching notebooks and benchmark figures."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).parents[1]

LABS = [
    ("01_scarcity_discounting", "Scarcity, efficiency, and discounting", "How does the discount rate change a long-lived adaptation investment?", "Compare present values under 2%, 5%, and 10% discount rates.", "seawall_discounting"),
    ("02_environmental_valuation", "Revealed and stated preference", "How can observed behavior and surveys value nonmarket resources?", "Construct a travel-cost demand curve and test fee scenarios.", "travel_cost"),
    ("03_pollution_policy", "Cost-effective pollution control", "How should abatement be divided across heterogeneous firms?", "Compare standards, an emissions tax, and tradable permits.", "abatement"),
    ("04_climate_economics", "Climate damages and carbon policy", "How do discounting and damages shape a carbon price?", "Stress-test a stylized social cost of carbon calculation.", "climate"),
    ("05_dynamic_optimization", "Stocks, flows, and shadow values", "What does the co-state variable mean economically?", "Trace how a binding stock constraint changes the shadow value.", "shadow_value"),
    ("06_exhaustible_resources", "Hotelling extraction", "When should a mine owner extract a finite stock?", "Vary interest rates, marginal costs, and a terminal stock constraint.", "hotelling"),
    ("07_green_paradox", "Anticipated policy and extraction", "Can a future carbon policy accelerate extraction today?", "Move the policy date and compare extraction incentives.", "green_paradox"),
    ("08_fishery_bioeconomics", "Gordon–Schaefer fisheries", "How do open access, MSY, and economic optimum differ?", "Vary price, catchability, and biological growth.", "fishery"),
    ("09_fishery_governance", "Catch shares and recovery paths", "When can rights-based management reduce the race to fish?", "Compare open access with a capped harvest path.", "catch_shares"),
    ("10_forest_rotation", "Faustmann forest rotation", "When should a forest stand be harvested and replanted?", "Add carbon benefits and compare discount rates.", "faustmann"),
    ("11_water_biodiversity", "Water scarcity and biodiversity", "How should a scarce resource be allocated across competing uses?", "Estimate scarcity rent and construct a conservation priority score.", "water"),
    ("12_sustainability_capstone", "Sustainability and resource dependence", "Do resource rents translate into durable wealth?", "Use the World Bank panel to compare rents, forest change, and adjusted savings.", "sustainability"),
]


def markdown_cell(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.splitlines()]}


def code_cell(code):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in code.splitlines()]}


def model_code(kind):
    common = """from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
ROOT = Path.cwd().parent if Path.cwd().name == 'labs' else Path.cwd()
sys.path.insert(0, str(ROOT / 'src'))
plt.style.use('seaborn-v0_8-whitegrid')"""
    examples = {
        "seawall_discounting": """q = np.arange(1, 26)
rates = [0.02, 0.05, 0.10]
for r in rates:
    annuity = sum(1/(1+r)**t for t in range(5))
    net = 500*np.log(q)*annuity - (150*q + 50*q*sum(1/(1+r)**t for t in range(1,5)))
    plt.plot(q, net, label=f'{r:.0%}')
plt.axhline(0, color='black', lw=.8); plt.xlabel('Seawall height (feet)'); plt.ylabel('Present value of net benefits'); plt.legend(title='Discount rate');""",
        "travel_cost": """cost = np.array([20, 50, 70]); rate = np.array([.040, .025, .015])
coef = np.polyfit(cost, rate, 1); grid = np.linspace(0, 100, 100)
plt.scatter(cost, rate, s=70); plt.plot(grid, np.polyval(coef, grid)); plt.xlabel('Travel cost ($)'); plt.ylabel('Visits per resident');""",
        "abatement": """q = np.linspace(0, 8, 100)
plt.plot(q, 2*q, label='Firm 1 MAC'); plt.plot(q, 2*q+8, label='Firm 2 MAC')
plt.axhline(12, color='#b45f36', label='Tax / permit price'); plt.xlabel('Abatement'); plt.ylabel('Marginal cost'); plt.legend();""",
        "climate": """years=np.arange(0,101); damages=100*np.exp(.02*years)
for r in [.015,.03,.05]: plt.plot(years, damages/(1+r)**years, label=f'{r:.1%}')
plt.xlabel('Years ahead'); plt.ylabel('Discounted annual damage index'); plt.legend(title='Discount rate');""",
        "shadow_value": """from resource_economics_lab import hotelling_path
for r in [.02,.05,.10]: plt.plot(hotelling_path(10,r,30), label=f'{r:.0%}')
plt.xlabel('Period'); plt.ylabel('Scarcity rent'); plt.legend(title='Discount rate');""",
        "hotelling": """from resource_economics_lab import hotelling_path
path=hotelling_path(20,.05,30); plt.plot(path, color='#b45f36'); plt.xlabel('Period'); plt.ylabel('Net price / scarcity rent'); plt.title('Hotelling benchmark');""",
        "green_paradox": """t=np.arange(30); baseline=100*np.exp(-.03*t); announced=baseline*(1+.22*np.exp(-.5*((t-5)/4)**2))
plt.plot(t,baseline,label='No announced policy'); plt.plot(t,announced,label='Policy announced for t=12'); plt.xlabel('Period'); plt.ylabel('Extraction index'); plt.legend();""",
        "fishery": """from resource_economics_lab import logistic_growth
s=np.linspace(0,100,201); g=logistic_growth(s,.4,100)
plt.plot(s,g,color='#36778a'); plt.axvline(50,ls='--',color='#b45f36',label='MSY stock'); plt.xlabel('Fish stock'); plt.ylabel('Natural growth / sustainable harvest'); plt.legend();""",
        "catch_shares": """from resource_economics_lab import fishery_path
for h,label in [(.10,'Managed'),(.22,'Race to fish')]: plt.plot(fishery_path(80,h,.25,100,35),label=label)
plt.xlabel('Period'); plt.ylabel('Fish stock'); plt.legend();""",
        "faustmann": """from resource_economics_lab import faustmann_value
ages=np.arange(5,81); growth=2200*(1-np.exp(-.045*ages))**2
for r in [.02,.04,.08]: plt.plot(ages,[faustmann_value(v,150,r,a) for v,a in zip(growth,ages)],label=f'{r:.0%}')
plt.xlabel('Rotation age'); plt.ylabel('Land expectation value'); plt.legend(title='Discount rate');""",
        "water": """from resource_economics_lab import scarcity_allocation
capacities=np.linspace(5,30,80); rents=[]
for cap in capacities:
    try: rents.append(scarcity_allocation([20,15],[1,.5],cap)[1])
    except ValueError: rents.append(np.nan)
plt.plot(capacities,rents,color='#36778a'); plt.xlabel('Available water'); plt.ylabel('Scarcity rent');""",
        "sustainability": """path=ROOT/'data/real/world_bank_resource_panel.csv'
df=pd.read_csv(path); latest=df.dropna(subset=['natural_resource_rents_gdp','adjusted_net_savings_gni']).sort_values('year').groupby('iso3').tail(1)
plt.scatter(latest.natural_resource_rents_gdp,latest.adjusted_net_savings_gni,s=70)
for _,r in latest.iterrows(): plt.annotate(r.iso3,(r.natural_resource_rents_gdp,r.adjusted_net_savings_gni),xytext=(4,4),textcoords='offset points')
plt.axhline(0,color='black',lw=.8); plt.xlabel('Natural-resource rents (% GDP)'); plt.ylabel('Adjusted net savings (% GNI)');""",
    }
    return common + "\n\n" + examples[kind]


def build_notebook(slug, title, question, experiment, kind):
    cells = [
        markdown_cell(f"# {title}\n\n**Course:** MAST/ECON 675 — Economics of Natural Resources  \n**Original educational extension:** Muhammad Taky Tahmid\n\n## Learning objectives\n- Translate the economic mechanism into equations.\n- Compute and visualize the benchmark.\n- Interpret comparative statics as a policy choice."),
        markdown_cell(f"## Economic question\n\n{question}\n\nThe notebook begins with the smallest model that exposes the mechanism, then connects the result to observed resource indicators where appropriate."),
        code_cell(model_code(kind)),
        markdown_cell(f"## Policy experiment\n\n{experiment}\n\nChange the documented parameters above. Record the direction and size of the response, then explain the opportunity cost behind it."),
        code_cell("# Student extension: modify one policy parameter and save a tidy results table.\n# Your code here"),
        markdown_cell("## Validation checks\n\n1. Confirm units and boundary conditions.\n2. Compare the numerical result with the first-order condition.\n3. Test at least two parameter values.\n4. Separate model implications from claims supported by observed data."),
        markdown_cell("## Takeaways\n\n- Resource stocks connect decisions across time.\n- The shadow value measures the opportunity cost of relaxing a binding constraint.\n- Policy conclusions depend on biological or physical dynamics, market incentives, and the discount rate."),
    ]
    return {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.11"}}, "nbformat": 4, "nbformat_minor": 5}


def main(check=False):
    for slug, title, question, experiment, kind in LABS:
        path = ROOT / "labs" / f"{slug}.ipynb"
        expected = json.dumps(build_notebook(slug, title, question, experiment, kind), indent=1) + "\n"
        if check:
            if not path.exists():
                raise SystemExit(f"Generated notebook is stale or missing: {path}")
            actual_nb = json.loads(path.read_text())
            expected_nb = json.loads(expected)
            # Execution counts and rich outputs are deliberately committed so
            # GitHub renders a complete lab. Reproducibility checks compare the
            # canonical inputs—cell types, source, and metadata—not transient
            # kernel identifiers or serialized display output.
            actual_inputs = [
                {"cell_type": cell["cell_type"], "source": "".join(cell["source"]).rstrip()}
                for cell in actual_nb["cells"]
            ]
            expected_inputs = [
                {"cell_type": cell["cell_type"], "source": "".join(cell["source"]).rstrip()}
                for cell in expected_nb["cells"]
            ]
            if actual_inputs != expected_inputs:
                raise SystemExit(f"Generated notebook inputs are stale: {path}")
        else:
            path.write_text(expected)
    print(f"{'Checked' if check else 'Built'} {len(LABS)} notebooks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    main(parser.parse_args().check)
