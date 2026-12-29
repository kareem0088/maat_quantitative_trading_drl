# System Architecture: Maat Quantitative Trading DRL

> This is the initial design of an exploratory project. Components and interfaces may change as findings require. See `project_scope.md` and `project_objectives.md`.

## 1. Overview

![Architecture diagram](architecture_diagram.png)

## 2. Components, Responsibilities and Dependencies

| Component | Responsibility | Depends on | Outputs | Module | Scope |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Data Engineering | Collect, clean, validate and store candle data; build longer bars | SOL/USDT 1s candles | Validated candles and bars | `src/data/` | Current |
| Statistical Analysis | Study distributions, volatility and market behaviour | Data Engineering | Findings that inform design | `notebooks/` | Current |
| Volume Profile Engine | POC, value area, HVN and LVN from traded volume | Data Engineering | Profile levels and structure | `src/volume_profile/` | Current |
| Kalman State Estimation | Latent price, trend and uncertainty | Data Engineering | States, residuals, boundaries | `src/features/kalman.py`, `src/intelligence/` | Current |
| Market Intelligence | Market state, acceptance or rejection, value migration | Volume Profile, Kalman | Regime and structure signals | `src/intelligence/` | Current |
| Feature Engineering | Build and normalise the observation | Volume Profile, Kalman, Market Intelligence | Feature vector | `src/features/` | Current |
| Deep RL Agent | Propose actions; PPO first | Features, portfolio state | Proposed action | `src/agents/` | Current |
| Risk Management | Approve, reduce or block actions | Proposed action, portfolio state | Approved action | `src/risk/` | Current |
| Trading Environment | Simulate fills, assumed spread, costs; keep portfolio; give reward | Features, approved action | Next state, reward, trades | `src/environment/` | Current |
| Backtesting and Evaluation | Out-of-sample tests and comparisons | Trained agent, environment | Metrics and report | `src/backtesting/`, `src/evaluation/` | Current |
| Experiment Tracking | Store parameters, metrics and models | Training, evaluation | Run history | `src/tracking/` | Current |
| Dashboard and API | Review runs and results | Experiment Tracking | Views and endpoints | `dashboard/`, `src/api/` | Current |
| Execution Engine | Send orders and sync positions | Risk Management, broker | Fills | `src/execution/` | Later |
| Live Monitoring | Watch a running system | Execution Engine | Alerts | `src/monitoring/` | Later |

## 3. Component Interactions

1. **Market data:** 1-second candles are validated, stored (Parquet) and aggregated.
2. **Kalman to features:** state estimates, uncertainty and residuals enter the feature vector and, with profile zones, define the price range.
3. **Observation:** features plus portfolio state form what the environment gives the agent.
4. **Action:** the agent proposes an action. Its exact action space is to be determined by experiments.
5. **Risk validation:** the risk engine checks every proposed action, **in both training and evaluation**, and approves, reduces or blocks it.
6. **Portfolio update:** the environment executes the approved action and updates positions, equity and drawdown.
7. **Results:** runs, metrics and models are logged to MLflow and shown in the dashboard and API.

## 4. Data Flow and Workflows

![Data flow diagram](data_flow_diagram.png)

| Workflow | Path | Scope |
| :--- | :--- | :--- |
| Research | Raw data → processing → statistical analysis → Volume Profile and Kalman → feature engineering | Current |
| Training and evaluation | Features → agent → risk check → environment → metrics and out-of-sample backtest | Current |
| Execution | Market data → intelligence → RL inference → risk validation → execution | Later |

**Decision frequency** (every second or at the close of a longer bar) is to be determined by exploration. The pipeline is designed to support both.

## 5. Architectural Principles

* **Modular architecture:** each component has one module and a clear input and output.
* **Separation of concerns:** the policy decides, the risk engine constrains, the environment simulates.
* **Reusable components:** training, evaluation and later execution share the same feature and risk code.
* **Configurable behaviour:** parameters live in `configs/*.yaml`.
* **Reproducible experiments:** fixed seeds, versioned configurations, MLflow logging.
* **Independent testing:** each core module has its own tests in `tests/`.
* **No lookahead:** features use only past and current data; normalisation is fitted on training data only.

Docker packages the environment so that runs can be repeated on another machine.

## 6. Handling Millions of Rows

Three years of 1-second candles is up to about 95 million rows, so no step should assume that all of it fits in memory.

| Concern | Approach |
| :--- | :--- |
| Storage | Parquet with compression, partitioned by year and month; raw files are never modified. |
| Processing | Polars lazy queries (`scan_parquet`), reading only the needed columns and periods, with streaming output (`sink_parquet`). |
| Memory | Compact data types and processing partition by partition. |
| Stateful steps | Kalman state, rolling windows and open bars are carried across partition boundaries. |
| Volume Profile | Aggregate candle volume into price bins per time block, then combine blocks into the required window. |
| Features | Computed once, saved with a data and configuration version, and reused. |
| Training | The environment reads prepared arrays (for example memory-mapped files), not raw candles, at each step. |
| Validation | Row counts, time order, duplicates and gaps are checked per partition. |

**Test:** results from partitioned processing must match a single-pass run on a small sample. Speed and memory use are measured before choosing anything more complex.
