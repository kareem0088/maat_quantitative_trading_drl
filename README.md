# Maat Quantitative Trading DRL

### A Volume Profile and Deep Reinforcement Learning Framework for Quantitative Trading

<p align="center">
  <strong>Volume Profile · State Estimation · Deep Reinforcement Learning · Risk Management</strong>
</p>

---

## Overview

**Maat Quantitative Trading DRL** is a quantitative trading research project, starting with **SOL/USDT (Binance Spot)**. Its aim is a **Deep Reinforcement Learning (DRL)** agent that makes trading decisions according to the **current state of the Volume Profile**, and seeks to be profitable by understanding **market structure and the movement of liquidity**.

The project is an **exploration before it is a product**. Deep Reinforcement Learning and Volume Profile are its fixed core. Kalman filtering is part of the initial design, PPO is the starting algorithm, and methods, features and parameters may change as the evidence requires.

The central question:

> Can a DRL agent that reads market structure through the Volume Profile learn decisions that remain profitable on data it has never seen, within defined risk limits?

> **Project Status:** Under Development 🚧

---

## Project Objectives

The primary objectives are:

- Develop a high-performance historical market data processing infrastructure.
- Analyze financial market behavior and statistical properties.
- Explore market structure and liquidity through the Volume Profile.
- Estimate latent market states using Kalman Filtering.
- Identify dynamic price boundaries by combining Kalman estimates with Volume Profile zones.
- Develop market regime detection capabilities.
- Extract advanced technical and market microstructure features.
- Build a custom Reinforcement Learning trading environment.
- Train autonomous trading agents using Deep Reinforcement Learning.
- Implement independent risk management mechanisms.
- Evaluate trading policies under realistic execution conditions.
- Investigate policy robustness and out-of-sample generalization.

---

## Current Scope

The current work **ends with an out-of-sample backtest and a clear conclusion, even if negative**: what worked, what did not, and why.

| In scope | Later |
|---|---|
| 3 years of SOL/USDT Binance Spot 1-second candles, Volume Profile, Kalman filtering, DRL agent, risk management, backtesting, MLflow, dashboard, API and Docker | Paper trading, live trading, broker execution, production deployment and live monitoring |

All documents: [Documentation Index](docs/index.md). Start with [Objectives](docs/project_objectives.md), [Scope](docs/project_scope.md), [Architecture](docs/architecture.md) and [Methodology](docs/methodology.md).

---

## System Architecture

The system follows a modular architecture consisting of interconnected components.

```text
                 Historical 1s Candles
                         |
                         v
                 Data Engineering
                         |
                         v
                Statistical Analysis
                         |
                         v
          Volume Profile + Kalman Estimation
                         |
                         v
                Market Intelligence
                         |
                         v
                Feature Engineering
                         |
                         v
                Trading Environment
                         |
                         v
               Deep RL Trading Agent
                         |
                         v
        Risk Management (training & evaluation)
                         |
                         v
          Backtesting & Performance Evaluation
                         |
                         v
        Execution Engine & Paper Trading (later)
```

---

## Core Components

The capabilities and module paths below describe the planned design; only the package skeletons, configuration loading and logging exist today.

### 1. Data Engineering

Responsible for collecting, processing, validating, and storing historical market data.

Key capabilities:

- SOL/USDT Binance Spot 1-second candles (real traded volume), 3 years in 36 monthly Parquet files.
- High-performance processing using Polars.
- Parquet-based storage.
- Timestamp normalization.
- Duplicate and invalid record detection.
- Data quality validation.
- Multi-timeframe OHLCV aggregation.
- Handling millions of rows: partitioned Parquet, lazy and streaming processing, and state carried across partitions.

Main modules:

- `src/data/collectors/`
- `src/data/processing.py`
- `src/data/validation.py`
- `src/data/storage.py`

### 2. Volume Profile

Reads market structure and liquidity from traded volume.

Expected capabilities:

- Point of Control (POC) and value area.
- High and Low Volume Nodes (HVN, LVN).
- Acceptance and rejection around the value area.
- Value migration between periods.

The profile window is to be determined through exploration.

Main modules:

- `src/volume_profile/profile.py`

### 3. Kalman State Estimation

Estimates the underlying dynamic market state using Kalman-based statistical models.

Expected capabilities:

- Latent price estimation.
- Trend estimation.
- Trend velocity and acceleration.
- State uncertainty estimation.
- Innovation and residual analysis.
- Dynamic upper and lower trading boundaries.

Main modules:

- `src/features/kalman.py`
- `src/intelligence/state_estimator.py`
- `src/intelligence/uncertainty.py`

### 4. Market Intelligence

Transforms market observations and statistical estimates into meaningful market state representations.

Expected capabilities:

- Market regime detection.
- Trending and ranging condition identification.
- Volatility analysis.
- Market state interpretation.
- Structural change detection.
- Market uncertainty assessment.

Main modules:

- `src/intelligence/regime_detector.py`
- `src/intelligence/market_analyzer.py`

### 5. Feature Engineering

Develops advanced features representing price behavior, volatility, and market microstructure.

Expected capabilities:

- Technical indicators.
- Momentum and price action features.
- Volatility features.
- Intrabar range and trade activity analysis.
- Market microstructure features (trade count, taker buy volume).
- Kalman-derived features.
- Volume Profile features.
- Feature normalization and integration.

Main modules:

- `src/features/technical.py`
- `src/features/microstructure.py`
- `src/features/volatility.py`
- `src/features/feature_pipeline.py`

### 6. Trading Environment

Provides a custom simulation environment where the RL agent interacts with historical market data.

Expected capabilities:

- Market observation representation.
- Trading action management.
- Position and portfolio management.
- Execution simulation (assumed spread, no historical bid/ask).
- Transaction cost modeling.
- Slippage simulation.
- Reward calculation.
- Episode management.

Main modules:

- `src/environment/trading_env.py`
- `src/environment/observation.py`
- `src/environment/action_space.py`
- `src/environment/portfolio.py`
- `src/environment/execution_simulator.py`

### 7. Deep Reinforcement Learning

Develops autonomous trading agents capable of learning trading policies through interaction with the custom environment.

Initial research direction:

- Proximal Policy Optimization (PPO).
- Recurrent PPO experiments.
- Policy network architecture.
- Reward function design.
- Training optimization.
- Model checkpointing.
- Policy evaluation.

Main modules:

- `src/agents/base_agent.py`
- `src/agents/ppo_agent.py`
- `src/agents/recurrent_ppo.py`
- `src/agents/policy.py`

### 8. Risk Management

An independent risk control system responsible for managing portfolio exposure and validating trading decisions.

Expected capabilities:

- Dynamic position sizing.
- Maximum drawdown protection.
- Exposure constraints.
- Portfolio risk management.
- Stop-loss and take-profit controls.
- Emergency trading halt.

The module is independent of the agent and checks its actions in both training and evaluation. Initial limits, open to revision after experiments: **5% maximum drawdown** and **1% daily loss**. Details: [Risk Management](docs/risk_management.md).

Main modules:

- `src/risk/risk_manager.py`
- `src/risk/position_sizing.py`
- `src/risk/drawdown_control.py`
- `src/risk/exposure_control.py`

### 9. Execution Engine (later, outside the current scope)

Responsible for managing trading orders and connecting the trading system to a broker.

Expected capabilities:

- Broker integration.
- Order management.
- Execution handling.
- Position synchronization.
- Paper trading.
- Execution error handling.

Main modules:

- `src/execution/order_manager.py`
- `src/execution/paper_trading.py`

### 10. Backtesting & Evaluation

Evaluates the performance, robustness, and generalization capabilities of trained trading policies.

Evaluation metrics include:

- Net Returns.
- Sharpe Ratio.
- Sortino Ratio.
- Maximum Drawdown.
- Profit Factor.
- Win Rate.
- Risk-Adjusted Returns.

Validation methodologies:

- Chronological train-validation-test splitting.
- Walk-Forward Validation.
- Out-of-Sample Testing.
- Transaction Cost Sensitivity Analysis.
- Ablation Studies.
- Robustness Testing.

Main modules:

- `src/backtesting/`
- `src/evaluation/`

### 11. Experiment Tracking & Monitoring

Provides experiment tracking and monitoring capabilities.

Expected capabilities:

- MLflow experiment tracking.
- Hyperparameter logging.
- Training performance monitoring.
- Model checkpoint tracking.
- Trading activity logging.
- Agent performance monitoring.

Main modules:

- `src/tracking/`
- `src/monitoring/`

---

## Project Structure

```text
maat_quantitative_trading_drl/
├── configs/       YAML settings, one file per area
├── dashboard/     Streamlit app (planned)
├── data/          raw/, interim/, processed/, external/ (not committed)
├── docs/          Documentation, see docs/index.md
├── experiments/   Experiment definitions and outputs
├── models/        checkpoints/, policies/, artifacts/
├── notebooks/     Numbered research notebooks
├── scripts/       Command-line entry points (planned)
├── src/           data, volume_profile, features, intelligence, environment,
│                  agents, risk, backtesting, evaluation, execution (later),
│                  monitoring, tracking, api, config.py, logging_config.py
├── tests/         Automated tests
├── tracking/      Local MLflow data
├── pyproject.toml, uv.lock, requirements.txt, requirements-dev.txt
└── README.md
```

Most modules, configuration files and notebooks are still empty placeholders. See [Directory Structure](docs/directory_structure.md) for module responsibilities and [Traceability](docs/traceability.md) for the task that creates each file.

---

## Research Notebooks

Research and experimentation are organized into sequential notebooks.

| Notebook | Research Focus |
|---|---|
| 01 | Market Data Exploratory Data Analysis |
| 02 | Data Preprocessing |
| 03 | Kalman State Estimation |
| 04 | Volume Profile Analysis |
| 05 | Market Regime Detection |
| 06 | Feature Engineering |
| 07 | Trading Environment |
| 08 | Baseline Trading Strategies |
| 09 | PPO Experiments |
| 10 | Recurrent PPO Experiments |
| 11 | Model Evaluation |
| 12 | Ablation Studies |

Research notebooks are intended for exploration, visualization, experimentation, and validation.

Reusable and finalized implementations will be maintained within the corresponding `src/` modules.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Polars, Pandas, NumPy |
| Data Storage | Apache Parquet, PyArrow |
| Statistical Computing | SciPy, Statsmodels |
| State Estimation | Kalman Filtering |
| Deep Learning | PyTorch |
| Reinforcement Learning | Stable-Baselines3, SB3-Contrib |
| RL Environment | Gymnasium |
| Experiment Tracking | MLflow |
| Market Data | SOL/USDT Binance Spot 1-second candles |
| API Development | FastAPI (planned) |
| Dashboard | Streamlit (planned) |
| Testing | Pytest |
| Code Quality | Ruff |
| Containerization | Docker (planned) |
| Version Control | Git, GitHub |

---

## Configuration Management

The `configs/` directory contains YAML-based configuration files for different system components.

| Configuration | Responsibility |
|---|---|
| `data.yaml` | Data collection and processing |
| `volume_profile.yaml` | Profile window, price bins and value area |
| `kalman.yaml` | Kalman filtering parameters |
| `features.yaml` | Feature engineering settings |
| `environment.yaml` | Trading environment configuration |
| `ppo.yaml` | PPO training parameters |
| `risk.yaml` | Risk management settings |
| `base.yaml` | Global seed and logging |
| `evaluation.yaml` | Evaluation and validation settings |

Centralized configuration management allows experiments to be modified without changing the underlying implementation.

---

## Experiment Tracking

MLflow is planned as the primary experiment tracking framework.

Tracked information will include:

- Model hyperparameters.
- Volume Profile configurations.
- Kalman configurations.
- Feature configurations.
- Reward function parameters.
- Training rewards.
- Evaluation metrics.
- Model checkpoints.
- Experimental artifacts.

The objective is to maintain reproducible experiments and enable systematic comparisons between different trading policies.

---

## Research & Development Roadmap

| Phase | Name | Status |
|---|---|---|
| P01 | System Architecture & Project Setup | In Progress |
| P02 | Historical Market Data Preparation | Planned |
| P03 | Statistical EDA & Financial Market Research | Planned |
| P04 | Kalman State Estimation | Planned |
| P05 | Market Intelligence & Feature Engineering (includes Volume Profile) | Planned |
| P06 | Trading Environment Engineering | Planned |
| P07 | Deep Reinforcement Learning | Planned |
| P08 | Risk Management & Execution (execution is later) | Planned |
| P09 | Validation, Backtesting & Research | Planned |
| P10 | Deployment, Monitoring & Documentation | Planned (live deployment later) |

Tasks per phase: [Traceability](docs/traceability.md).

---

## Experimental Research

An important research objective is to investigate the actual contribution of each architectural component rather than assuming that increased model complexity produces better results.

Planned experiments include:

- PPO with conventional market features.
- PPO with and without Volume Profile features.
- PPO with Kalman-derived features.
- PPO with Market Regime Detection.
- Recurrent PPO versus standard PPO.
- Alternative reward function designs.
- Different trading observation representations.
- Risk management impact analysis.
- Dynamic trading boundary utilization.

The objective is to measure whether each component improves generalization, robustness, and risk-adjusted performance.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/kareem0088/maat_quantitative_trading_drl.git

cd maat_quantitative_trading_drl
```

### 2. Create a Virtual Environment

Python **3.11 to 3.13** is required.

```bash
python -m venv .venv
```

Activate the environment:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip

pip install -e ".[dev]"
```

For the exact versions recorded in the lock file, install the pinned export first, then the project itself:

```bash
pip install -r requirements-dev.txt   # or requirements.txt for runtime only
pip install -e . --no-deps
```

With [uv](https://docs.astral.sh/uv/), one command creates `.venv` and installs the locked environment:

```bash
uv sync --extra dev
```

Verify the installation:

```bash
pytest tests/test_environment_setup.py
```

Dependency groups, version constraints and how to update the lock file are described in [Environment Setup](docs/environment_setup.md).

### 4. Set Up Development Tools

```bash
pre-commit install            # lint and format automatically before each commit
python -m ipykernel install --user --name maat --display-name "Python (maat)"
```

Select the **Python (maat)** kernel in Jupyter. Code style, naming, typing, docstring and notebook conventions are in [Development Guidelines](docs/development_guidelines.md).

### 5. Secrets

Credentials never go in YAML or Git. Keep them in environment variables or a local `.env` file, which Git ignores.

---

## Usage

The pipeline is not implemented yet: there are no data, training or backtest commands. What works today:

```bash
pytest            # run the tests
ruff check .      # lint
```

Load the configuration and set up logging:

```python
from src.config import load_all, set_seed
from src.logging_config import setup_logging

cfg = load_all()
set_seed(cfg["base"]["seed"])
setup_logging(cfg["base"]["logging"]["level"], cfg["base"]["logging"]["directory"])
```

See [Configuration and Logging](docs/configuration.md) for overrides.

---

## Testing

Pytest will be used to validate individual components and system integration.

Run the test suite:

```bash
pytest tests/ -v
```

The testing framework will cover:

- Data collection and processing.
- Volume Profile computation.
- Kalman state estimation.
- Feature engineering.
- Trading environment behavior.
- Risk management.
- Execution components.

---

## Reproducibility

Reproducibility is a fundamental engineering principle throughout the project.

The system aims to ensure:

- Consistent data processing.
- Version-controlled configurations.
- Reproducible training experiments.
- Controlled random seeds.
- Experiment tracking.
- Model checkpoint management.
- Documented evaluation procedures.

---

## Current Development Status

The project is currently in its initial architecture and setup stage.

The development roadmap prioritizes:

1. Establishing the project architecture.
2. Building the historical market data infrastructure.
3. Conducting financial market statistical and Volume Profile research.
4. Developing the Kalman state estimation engine.
5. Building the market intelligence pipeline.
6. Implementing the custom RL trading environment.
7. Training and evaluating Deep RL agents.
8. Validating the system through out-of-sample backtesting.

No profitability claims are made at this stage. All trading strategies and learned policies require rigorous historical and out-of-sample validation.

---

## Disclaimer

This project is developed for educational, research, and quantitative trading system development purposes.

It does not constitute financial or investment advice.

Historical backtesting results do not guarantee future performance. Trading financial instruments, including crypto assets such as SOL, involves substantial financial risk.

Paper trading and live trading are not part of the current development scope.

---
