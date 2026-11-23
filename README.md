# Maat Quantitative Trading DRL

### A Kalman-Enhanced Deep Reinforcement Learning Framework for Quantitative Trading

<p align="center">
  <strong>Market Intelligence · State Estimation · Deep Reinforcement Learning · Risk Management</strong>
</p>

---

## Overview

**Maat Quantitative Trading DRL** is an end-to-end quantitative trading research project focused on developing an intelligent and autonomous trading system for financial markets, initially targeting **Gold (XAUUSD)**.

The project combines Kalman Filtering, Financial Time Series Analysis, Market Regime Detection, and Deep Reinforcement Learning to estimate dynamic market conditions and develop adaptive trading policies.

Instead of relying exclusively on conventional price prediction, the system explores sequential decision-making, enabling an intelligent trading agent to learn when to enter, exit, hold, or avoid market positions through interaction with a custom trading environment.

The initial architecture integrates a Kalman-based state estimation engine with PPO-based Deep Reinforcement Learning, supported by an independent risk management framework and realistic trading simulation.

> **Project Status:** Under Development 🚧

---

## Project Objectives

The primary objectives are:

- Develop a high-performance historical tick data processing infrastructure.
- Analyze financial market behavior and statistical properties.
- Estimate latent market states using Kalman Filtering.
- Identify dynamic price boundaries and market conditions.
- Develop market regime detection capabilities.
- Extract advanced technical and market microstructure features.
- Build a custom Reinforcement Learning trading environment.
- Train autonomous trading agents using Deep Reinforcement Learning.
- Implement independent risk management mechanisms.
- Evaluate trading policies under realistic execution conditions.
- Investigate policy robustness and out-of-sample generalization.

---

## System Architecture

The system follows a modular architecture consisting of interconnected components.

```text
                 Historical Tick Data
                         |
                         v
                 Data Engineering
                         |
                         v
                Statistical Analysis
                         |
                         v
               Kalman State Estimation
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
                 Risk Management
                         |
                         v
                 Execution Engine
                         |
                +--------+--------+
                |                 |
                v                 v
             Backtesting     Paper Trading
                |                 |
                +--------+--------+
                         |
                         v
                Performance Evaluation
                         |
                         v
                 Monitoring System
```

---

## Core Components

### 1. Data Engineering

Responsible for collecting, processing, validating, and storing historical market data.

Key capabilities:

- MetaTrader 5 historical tick data collection.
- Tick data simulation.
- High-performance processing using Polars.
- Parquet-based storage.
- Timestamp normalization.
- Duplicate and invalid record detection.
- Data quality validation.
- Multi-timeframe OHLCV aggregation.

Main modules:

- `src/data/collectors/`
- `src/data/processing.py`
- `src/data/validation.py`
- `src/data/storage.py`

### 2. Kalman State Estimation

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

### 3. Market Intelligence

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

### 4. Feature Engineering

Develops advanced features representing price behavior, volatility, and market microstructure.

Expected capabilities:

- Technical indicators.
- Momentum and price action features.
- Volatility features.
- Bid-ask spread analysis.
- Tick-based market microstructure features.
- Kalman-derived features.
- Feature normalization and integration.

Main modules:

- `src/features/technical.py`
- `src/features/microstructure.py`
- `src/features/volatility.py`
- `src/features/feature_pipeline.py`

### 5. Trading Environment

Provides a custom simulation environment where the RL agent interacts with historical market data.

Expected capabilities:

- Market observation representation.
- Trading action management.
- Position and portfolio management.
- Bid-ask execution simulation.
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

### 6. Deep Reinforcement Learning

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

### 7. Risk Management

An independent risk control system responsible for managing portfolio exposure and validating trading decisions.

Expected capabilities:

- Dynamic position sizing.
- Maximum drawdown protection.
- Exposure constraints.
- Portfolio risk management.
- Stop-loss and take-profit controls.
- Emergency trading halt.

Main modules:

- `src/risk/risk_manager.py`
- `src/risk/position_sizing.py`
- `src/risk/drawdown_control.py`
- `src/risk/exposure_control.py`

### 8. Execution Engine

Responsible for managing trading orders and connecting the trading system to MetaTrader 5.

Expected capabilities:

- MT5 integration.
- Order management.
- Execution handling.
- Position synchronization.
- Paper trading.
- Execution error handling.

Main modules:

- `src/execution/order_manager.py`
- `src/execution/mt5_executor.py`
- `src/execution/paper_trading.py`

### 9. Backtesting & Evaluation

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

### 10. Experiment Tracking & Monitoring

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

The project follows a modular architecture separating research, production code, data infrastructure, experiments, and deployment components.

```text
maat_quantitative_trading_drl/
│
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   ├── 01_tick_data_eda.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_kalman_state_estimation.ipynb
│   ├── 04_market_regime_detection.ipynb
│   ├── 05_feature_engineering.ipynb
│   ├── 06_trading_environment.ipynb
│   ├── 07_baseline_strategies.ipynb
│   ├── 08_ppo_experiments.ipynb
│   ├── 09_recurrent_ppo_experiments.ipynb
│   ├── 10_model_evaluation.ipynb
│   └── 11_ablation_studies.ipynb
│
├── src/
│   ├── data/
│   │   ├── collectors/
│   │   │   ├── mt5_collector.py
│   │   │   └── tick_simulator.py
│   │   ├── processing.py
│   │   ├── validation.py
│   │   └── storage.py
│   │
│   ├── features/
│   │   ├── kalman.py
│   │   ├── technical.py
│   │   ├── microstructure.py
│   │   ├── volatility.py
│   │   └── feature_pipeline.py
│   │
│   ├── intelligence/
│   │   ├── state_estimator.py
│   │   ├── regime_detector.py
│   │   ├── market_analyzer.py
│   │   └── uncertainty.py
│   │
│   ├── environment/
│   │   ├── trading_env.py
│   │   ├── observation.py
│   │   ├── action_space.py
│   │   ├── portfolio.py
│   │   └── execution_simulator.py
│   │
│   ├── agents/
│   │   ├── base_agent.py
│   │   ├── ppo_agent.py
│   │   ├── recurrent_ppo.py
│   │   └── policy.py
│   │
│   ├── risk/
│   │   ├── risk_manager.py
│   │   ├── position_sizing.py
│   │   ├── drawdown_control.py
│   │   └── exposure_control.py
│   │
│   ├── execution/
│   │   ├── order_manager.py
│   │   ├── mt5_executor.py
│   │   └── paper_trading.py
│   │
│   ├── backtesting/
│   │   ├── backtester.py
│   │   ├── walk_forward.py
│   │   └── performance.py
│   │
│   ├── evaluation/
│   │   ├── metrics.py
│   │   ├── benchmarks.py
│   │   ├── robustness.py
│   │   └── ablation.py
│   │
│   ├── monitoring/
│   │   ├── agent_monitor.py
│   │   └── trading_logger.py
│   │
│   ├── tracking/
│   │   ├── mlflow_setup.py
│   │   └── experiment_logger.py
│   │
│   ├── api/
│   │   └── main.py
│   │
│   ├── config.py
│   └── main.py
│
├── configs/
│   ├── data.yaml
│   ├── kalman.yaml
│   ├── features.yaml
│   ├── environment.yaml
│   ├── ppo.yaml
│   ├── risk.yaml
│   └── evaluation.yaml
│
├── models/
│   ├── checkpoints/
│   ├── policies/
│   └── artifacts/
│
├── experiments/
├── tracking/
│
├── dashboard/
│   ├── app.py
│   ├── components/
│   └── pages/
│
├── tests/
│   ├── test_data.py
│   ├── test_kalman.py
│   ├── test_features.py
│   ├── test_environment.py
│   ├── test_risk.py
│   └── test_execution.py
│
├── scripts/
│   ├── collect_data.py
│   ├── preprocess_data.py
│   ├── train_agent.py
│   ├── evaluate_agent.py
│   └── run_backtest.py
│
├── docs/
│   ├── architecture.md
│   ├── methodology.md
│   ├── experiments.md
│   └── risk_management.md
│
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Research Notebooks

Research and experimentation are organized into sequential notebooks.

| Notebook | Research Focus |
|---|---|
| 01 | Tick Data Exploratory Data Analysis |
| 02 | Data Preprocessing |
| 03 | Kalman State Estimation |
| 04 | Market Regime Detection |
| 05 | Feature Engineering |
| 06 | Trading Environment |
| 07 | Baseline Trading Strategies |
| 08 | PPO Experiments |
| 09 | Recurrent PPO Experiments |
| 10 | Model Evaluation |
| 11 | Ablation Studies |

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
| Financial Data | MetaTrader 5 |
| API Development | FastAPI |
| Dashboard | Streamlit |
| Testing | Pytest |
| Code Quality | Ruff |
| Containerization | Docker |
| Version Control | Git, GitHub |

---

## Configuration Management

The `configs/` directory contains YAML-based configuration files for different system components.

| Configuration | Responsibility |
|---|---|
| `data.yaml` | Data collection and processing |
| `kalman.yaml` | Kalman filtering parameters |
| `features.yaml` | Feature engineering settings |
| `environment.yaml` | Trading environment configuration |
| `ppo.yaml` | PPO training parameters |
| `risk.yaml` | Risk management settings |
| `evaluation.yaml` | Evaluation and validation settings |

Centralized configuration management allows experiments to be modified without changing the underlying implementation.

---

## Experiment Tracking

MLflow is planned as the primary experiment tracking framework.

Tracked information will include:

- Model hyperparameters.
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

The development process is organized into twelve architectural pillars.

| Phase | Architecture Pillar | Status |
|---|---|---|
| P01 | System Architecture & Project Setup | In Progress |
| P02 | Data Engineering & Tick Data Infrastructure | Planned |
| P03 | Statistical EDA & Financial Market Research | Planned |
| P04 | Kalman State Estimation | Planned |
| P05 | Market Intelligence & Feature Engineering | Planned |
| P06 | Trading Environment Engineering | Planned |
| P07 | Deep Reinforcement Learning | Planned |
| P08 | Risk Management & Portfolio Control | Planned |
| P09 | Validation, Backtesting & Quantitative Research | Planned |
| P10 | Execution Engine & Paper Trading | Planned |
| P11 | Deployment, Monitoring & Dashboard | Planned |
| P12 | Testing, Documentation & Project Release | Planned |

---

## Experimental Research

An important research objective is to investigate the actual contribution of each architectural component rather than assuming that increased model complexity produces better results.

Planned experiments include:

- PPO with conventional market features.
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
git clone https://github.com/YOUR_USERNAME/maat_quantitative_trading_drl.git

cd maat_quantitative_trading_drl
```

### 2. Create a Virtual Environment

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

Alternatively:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file using `.env.example` as a reference when required.

Never commit credentials, trading account information, or sensitive configuration files.

---

## Testing

Pytest will be used to validate individual components and system integration.

Run the test suite:

```bash
pytest tests/ -v
```

The testing framework will cover:

- Data collection and processing.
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
2. Building the historical tick data infrastructure.
3. Conducting financial market statistical research.
4. Developing the Kalman state estimation engine.
5. Building the market intelligence pipeline.
6. Implementing the custom RL trading environment.
7. Training and evaluating Deep RL agents.
8. Validating the system through historical backtesting and paper trading.

No profitability claims are made at this stage. All trading strategies and learned policies require rigorous historical and out-of-sample validation.

---

## Disclaimer

This project is developed for educational, research, and quantitative trading system development purposes.

It does not constitute financial or investment advice.

Historical backtesting results do not guarantee future performance. Trading financial instruments, including Gold (XAUUSD), involves substantial financial risk.

Live trading deployment is not part of the initial development scope.

---
