# Project Scope: Maat Quantitative Trading DRL

> Maat is an exploration. This scope describes the current boundaries and may change as findings require. Significant changes are recorded with their reason. See `project_objectives.md` for the goals.

## 1. Current Scope Boundary

The current work **ends with an out-of-sample backtest and a clear conclusion**, even if negative.

## 2. In Scope

| Area | Included |
| :--- | :--- |
| **Data** | Gold (XAUUSD) CFD tick data covering 1 to 3 years: collection, cleaning, validation and storage. |
| **Market study** | Statistical analysis and Volume Profile exploration, using tick volume as a proxy. |
| **State and range** | Kalman filtering, market state detection, feature engineering and range boundaries. |
| **Environment** | Custom trading environment with spreads, costs and execution simulation. |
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
* Other assets beyond gold.

## 5. Deliverables

1. A reproducible tick data pipeline with quality checks.
2. A documented study of market behaviour and Volume Profile.
3. A trading environment, agent and independent risk module.
4. Logged experiments in MLflow.
5. A dashboard, API and Docker setup for running and reviewing the work.
6. A final report: what worked, what did not, and why.

## 6. Assumptions and Risks

| Assumption or risk | Effect |
| :--- | :--- |
| CFD data is closely similar to real market data. | Open to verification; findings depend on it. |
| Tick volume stands in for traded volume. | May distort the Volume Profile. |
| 1 to 3 years of data is enough. | May cover too few market regimes. |
| The agent may overfit historical data. | Test data stays untouched until evaluation. |
