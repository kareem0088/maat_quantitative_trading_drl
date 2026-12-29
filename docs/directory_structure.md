# Directory Structure: Maat Quantitative Trading DRL

> The structure follows `architecture.md`. It is the starting layout of an exploratory project and may change. Modules are placeholders until implemented.

## 1. Root

| Directory | Purpose | Used by |
| :--- | :--- | :--- |
| `data/` | `raw/` (never modified), `interim/`, `processed/`, `external/` | `src/data/` writes; features and environment read |
| `notebooks/` | Exploration and validation | Imports from `src/` |
| `src/` | Production source code | Notebooks, scripts, tests, dashboard |
| `configs/` | YAML settings, one file per area | `src/`, `scripts/` |
| `models/` | `checkpoints/`, `policies/`, `artifacts/` | Agents, evaluation |
| `experiments/` | Experiment definitions and outputs | Scripts, notebooks |
| `tracking/` | Local MLflow data | `src/tracking/` |
| `dashboard/` | Streamlit app (`app.py`, `components/`, `pages/`) | Reads tracking results |
| `tests/` | Automated tests | Imports from `src/` |
| `scripts/` | Command-line entry points | Calls `src/` |
| `docs/` | Project documentation | Readers |

Root files: `README.md`, `pyproject.toml`, `requirements.txt`, `Dockerfile`, `docker-compose.yml`, `.gitignore`, `.dockerignore`.

## 2. Source Modules

| Module | Responsibility | May import from |
| :--- | :--- | :--- |
| `src/data/` | Collection, processing, validation, storage | none |
| `src/volume_profile/` | POC, value area, HVN and LVN from traded volume | `data` |
| `src/features/` | Kalman filtering and feature engineering, including profile features | `data`, `volume_profile`, `intelligence` |
| `src/intelligence/` | Market state, regimes, acceptance/rejection, value migration | `data`, `volume_profile`, Kalman in `features` |
| `src/risk/` | Independent risk checks | none |
| `src/environment/` | RL environment, portfolio, simulated fills | `data`, `features`, `risk` |
| `src/agents/` | RL algorithms and policies | `environment` |
| `src/backtesting/` | Historical and walk-forward simulation | `environment`, `agents`, `risk` |
| `src/evaluation/` | Metrics, benchmarks, robustness, ablation | `backtesting` |
| `src/execution/` | Order handling (later, outside current scope) | `risk` |
| `src/monitoring/` | Agent and trading logs | none |
| `src/tracking/` | MLflow integration | none |
| `src/api/` | Application interfaces | `tracking`, `evaluation` |

Shared settings are in `src/config.py` and logging setup in `src/logging_config.py`, which any module may import. `src/main.py` is the application entry point.

## 3. Avoiding Circular Dependencies

* Dependencies point one way, as listed above.
* `volume_profile/` depends only on `data/`.
* `features/` and `intelligence/` use each other in one direction per file: `intelligence/` may import `features/kalman.py`, and `features/feature_pipeline.py` may import `intelligence/`. `features/kalman.py` imports neither.
* `risk/` receives actions and portfolio state as inputs and does not import the agent or environment.

## 4. Notebook Naming

`NN_short_topic.ipynb`: two-digit order, lowercase words joined by underscores.

`01_tick_data_eda`, `02_data_preprocessing`, `03_kalman_state_estimation`, `04_volume_profile_analysis`, `05_market_regime_detection`, `06_feature_engineering`, `07_trading_environment`, `08_baseline_strategies`, `09_ppo_experiments`, `10_recurrent_ppo_experiments`, `11_model_evaluation`, `12_ablation_studies`

Reusable code moves from notebooks into `src/`.

## 5. Python Packages

* Every folder under `src/` with code has an `__init__.py`.
* Module and package names are lowercase with underscores.
* Import through the package: `from src.volume_profile import profile`.
* Install for development with `pip install -e ".[dev]"`, then run `pytest`. `tests/test_package_structure.py` imports every module.
