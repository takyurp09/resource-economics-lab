# Resource Economics Lab

[![reproducibility](https://github.com/takyurp09/resource-economics-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/takyurp09/resource-economics-lab/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-183f32)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-b45f36)](LICENSE)

**Resource Economics Lab turns scarcity, stocks, and time into models students can derive, compute, test, and question.** Twelve paired lecture modules and notebooks move from environmental valuation to dynamic management of minerals, fisheries, forests, water, and biodiversity. The sequence serves an undergraduate course while giving master's students deeper optimization, validation, and policy-analysis extensions.

**Author:** Muhammad Taky Tahmid  
**Course foundation:** MAST/ECON 675, *Economics of Natural Resources*, Fall 2022  
**Instructor:** Dr. Anna Birkenbach, University of Delaware

> This independent educational extension is based on skills and topics developed in the course. It does not redistribute the instructor's slides, examinations, answer keys, or restricted readings.

## Start here

```bash
git clone https://github.com/takyurp09/resource-economics-lab.git
cd resource-economics-lab
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
python scripts/fetch_real_data.py
python scripts/build_course.py
jupyter lab
```

For Conda users: `conda env create -f environment.yml && conda activate resource-economics-lab`.

Open [`portal/index.html`](portal/index.html) for the visual course navigator or begin with [`labs/01_scarcity_discounting.ipynb`](labs/01_scarcity_discounting.ipynb).

All notebooks are committed with executed outputs, so GitHub displays the completed calculations and figures immediately. Run `make build` to regenerate and validate them locally.

## Curriculum

| Arc | Module | Demonstration | Central skill |
|---|---|---|---|
| Foundations | 01 Scarcity & discounting | Seawall benefit-cost analysis | Present value and sensitivity |
| Foundations | 02 Environmental valuation | Travel-cost demand | Nonmarket benefits |
| Policy | 03 Pollution policy | Three-firm abatement | Cost effectiveness |
| Policy | 04 Climate economics | Discounted damage paths | Intertemporal policy |
| Dynamics | 05 Dynamic optimization | Shadow-value paths | State and co-state intuition |
| Dynamics | 06 Exhaustible resources | Hotelling rent path | Intertemporal extraction |
| Dynamics | 07 Green Paradox | Anticipated-policy simulation | Announcement effects |
| Renewables | 08 Fishery bioeconomics | Gordon–Schaefer model | Open access, MSY, optimum |
| Renewables | 09 Fishery governance | Stock recovery scenarios | Rights and incentives |
| Renewables | 10 Forest rotation | Faustmann model | Infinite rotations and carbon |
| Allocation | 11 Water & biodiversity | Scarcity-rent allocation | Competing uses and priorities |
| Synthesis | 12 Sustainability capstone | World Bank country panel | Resource rents and durable wealth |

The full alignment appears in [`course/lecture_lab_matrix.md`](course/lecture_lab_matrix.md). Each notebook includes learning objectives, the economic question, a policy experiment, validation checks, and takeaways.

## What makes this repository different

- **Stocks are explicit.** Exhaustion, regeneration, and carrying capacity constrain current choices.
- **Theory is executable.** Small, tested Python functions correspond directly to equations students derive.
- **Real evidence enters carefully.** World Bank indicators add context without being presented as causal estimates.
- **Policy is comparative.** Students test taxes, quotas, catch shares, rotation incentives, scarcity pricing, and sustainability rules.
- **Claims are labeled.** The materials distinguish theoretical predictions, descriptive evidence, and causal claims.
- **Two depths are supported.** Core prompts emphasize intuition; graduate extensions add dynamic optimization and sensitivity analysis.

## Real-data layer

`scripts/fetch_real_data.py` downloads a compact country-year panel from the official World Bank API. It covers forest area, freshwater withdrawals, capture fisheries, natural-resource and oil rents, and adjusted net savings. The generated [`manifest.json`](data/real/manifest.json) records indicators, coverage, URL, timestamp, and SHA-256 checksum. See [`docs/data_sources.md`](docs/data_sources.md) and [`docs/provenance.md`](docs/provenance.md).

## Selected outputs

| Hotelling rent | Fishery growth | Forest rotation | Sustainability evidence |
|---|---|---|---|
| ![Hotelling paths](figures/hotelling_paths.png) | ![Fishery growth](figures/fishery_growth.png) | ![Faustmann rotation](figures/faustmann_rotation.png) | ![Resource sustainability](figures/resource_sustainability.png) |

## Reproducibility

```bash
make all     # fetch data, regenerate notebooks, run tests
make lint
```

GitHub Actions verifies that generated notebooks are current, the model functions satisfy economic invariants, all lecture–lab pairs exist, and Python files pass linting. Numerical examples are teaching benchmarks—not forecasts.

## Repository map

```text
modules/        concise lecture chapters
labs/           executable Jupyter demonstrations
src/            tested economic model functions
data/real/      public data and machine-readable provenance
course/         learning outcomes and lecture–lab alignment
assignments/    original assessment prompts
instructor/     teaching guide and rubrics
docs/           sources, provenance, and claim discipline
portal/         self-contained course navigator
tests/          model and curriculum validation
```

## Responsible reuse

Code and original text are available under the MIT License. External data retain their source terms. Cite the repository using [`CITATION.cff`](CITATION.cff). Instructors should adapt examples to local context and verify source updates before classroom use.
