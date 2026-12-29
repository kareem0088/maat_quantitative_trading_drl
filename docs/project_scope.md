# Project Scope: Maat Quantitative Trading DRL

> Maat is an exploration. This scope describes the current boundaries and may change as findings require. Significant changes are recorded with their reason. See `project_objectives.md` for the goals.

## 1. Current Scope Boundary

The current work **ends with an out-of-sample backtest and a clear conclusion**, even if negative.

## 2. In Scope

| Area | Included |
| :--- | :--- |
| **Data** | SOL/USDT Binance Spot 1-second candles covering 3 years (36 monthly Parquet files): cleaning, validation and storage. |
| **Market study** | Statistical analysis and Volume Profile exploration, using Binance Spot traded volume. |
| **State and range** | Kalman filtering, market state detection, feature engineering and range boundaries. |
| **Environment** | Custom trading environment with costs, assumed spread and execution simulation. |
| **Agent** | DRL training, starting with PPO; alternatives such as Recurrent PPO as findings require. |
| **Risk** | Independent risk module with initial limits of 5% maximum drawdown and 1% daily loss. |
| **Evaluation** | Out-of-sample backtest, baseline and component comparisons. |
| **Experiment tracking** | MLflow. |
| **Interfaces and packaging** | Simple Streamlit dashboard, FastAPI service and Docker. |

The dashboard, API and Docker support the research. They do not imply live deployment.

## 3. Out of Scope for Now

* Paper trading.
* Live trading with real money.
* Order execution through a broker.
* Production deployment and live monitoring.

These may be considered later if the results show the approach has merit.

## 4. To Be Determined by Exploration

* Trading style and holding period (scalping, intraday or swing).
* Volume Profile window.
* Agent action space.
* How Kalman boundaries and Volume Profile zones are combined.
* Other assets beyond SOL/USDT.
* Whether the agent is long-only, as on spot, or short selling is simulated.

## 5. Deliverables

1. A reproducible market data pipeline with quality checks.
2. A documented study of market behaviour and Volume Profile.
3. A trading environment, agent and independent risk module.
4. Logged experiments in MLflow.
5. A dashboard, API and Docker setup for running and reviewing the work.
6. A final report: what worked, what did not, and why.

## 6. Assumptions and Risks

| Assumption or risk | Effect |
| :--- | :--- |
| One exchange (Binance Spot) represents the SOL/USDT market. | Findings may not hold on other venues. |
| 1-second candles are detailed enough for the Volume Profile. | Volume placement inside a candle is approximated. |
| No historical bid/ask. | Spread and slippage are assumed; costs may be misjudged. |
| SOL is more volatile than gold. | The 1% daily loss limit may be reached often; reviewed after measuring. |
| 3 years of data is enough. | May cover too few market regimes. |
| The agent may overfit historical data. | Test data stays untouched until evaluation. |
