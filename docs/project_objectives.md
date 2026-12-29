# Project Objectives: Maat Quantitative Trading DRL

> **Nature of this document.** Maat is an exploration before it is a product. What is written here is the current starting point, not a specification. Methods, features, parameters and even objectives may be revised, replaced or dropped, and directions not planned today may be added as the evidence requires.

## 1. Vision

Build a **Deep Reinforcement Learning (DRL)** agent that makes sound trading decisions according to the **current state of the Volume Profile**, and that aims to be profitable by understanding **market structure and the movement of liquidity**.

## 2. Central Question

> Can a DRL agent that reads market structure through the Volume Profile learn decisions that remain profitable on data it has never seen, within defined risk limits?

The answer may be no. Establishing that clearly, and why, is a valid outcome.

## 3. Roadmap

The project is **at its start: architecture and setup**. The order below follows the project roadmap. It is a guide, not a commitment: findings may send us back to an earlier step or change the order.

| Step | Work | README phases |
| :--- | :--- | :--- |
| **1. Setup (current)** | Project architecture and setup | P01 |
| **2. Data and understanding** | Prepare 1-second candle data; study market behaviour and Volume Profile | P02, P03 |
| **3. Reading the market** | Kalman filtering, market state and features | P04, P05 |
| **4. Building the agent** | Trading environment, training and risk management | P06, P07, P08 |
| **5. Evaluation** | Out-of-sample backtest and conclusion | P09 |

**The current objective ends at step 5.** Paper trading and execution come later if the results show the approach has merit. The dashboard, API, Docker and final documentation (P10) support the research and do not imply live deployment.

## 4. What Is Fixed and What Is Open

| Status | Item |
| :--- | :--- |
| **Fixed** | Deep Reinforcement Learning and Volume Profile |
| **Starting point** | SOL/USDT on Binance Spot. Other assets may replace or join it. |
| **Core, provisionally** | Kalman filtering |
| **Initial algorithm** | PPO, open to alternatives |
| **Initial values** | Maximum drawdown 5%, daily loss 1% |
| **To be determined** | Profile window, agent action space |

## 5. Research Objectives

### 5.1 Understanding Market Structure through the Volume Profile
Explore historical 1-second candle data to learn how the agent can recognise:

* **Concentration and void zones:** Point of Control (POC), High and Low Volume Nodes (HVN, LVN).
* **Acceptance and rejection:** whether price settles outside the value area or returns to it.
* **Value migration:** how the value area moves between periods.
* **Market state:** trending, ranging and other regimes that emerge from the data.

**Data and volume:** the project uses **SOL/USDT 1-second candles from Binance Spot**, which carry the **traded volume** of that exchange. A candle does not show how volume was spread over its price range, so how it is assigned to price levels is to be determined. SOL/USDT was chosen for data availability and some similarity to the gold market; the similarity is not verified.

**Profile window:** session, rolling, multi-timeframe or another definition, to be chosen through exploration.

### 5.2 Estimating the Current Price Range
Define adaptive current upper and lower boundaries by **combining two views**:

* **Statistical:** Kalman estimates of the latent price, trend and uncertainty.
* **Structural:** value area and volume nodes from the Volume Profile.

How the two are combined is itself a research question. Kalman filtering is part of the initial design and will be changed or removed if it does not prove useful.

### 5.3 Learning Trading Decisions
* Build a custom trading environment that reflects the observed structure and behaviour, with realistic costs and execution. The data has no bid/ask, so the spread is an assumption.
* Start with **PPO**, and consider Recurrent PPO or other methods as findings require.
* Decide through experiments what the agent controls: entry, exit and waiting only, or also position size, stop and target.

## 6. Independent Risk Management

Risk management is a **separate module** that can override the agent's actions.

* **Maximum drawdown:** 5% from peak equity (initial value), with throttling or a trading halt when breached.
* **Daily loss:** 1% of account equity (initial value), with no new entries for the rest of the day when breached.
* **Exposure controls:** position size, aggregate exposure, trade frequency, cooldown and pre-execution action shielding.

The values may be revised after experiments. The independence of the module remains.

## 7. Research Principles

* **No lookahead:** every feature and estimate uses only information available at that moment.
* **Honest evaluation:** chronological splits, with test data kept untouched until evaluation.
* **Reproducibility:** fixed seeds, versioned configurations and logged experiments.
* **Traceable change:** every significant change of direction is recorded with its reason and the evidence behind it.
* **Criteria before results:** limits and evaluation rules are not adjusted to make a test result pass.

## 8. Definition of Success for the Current Objective

This objective succeeds when it delivers **a clear conclusion, even if negative**: what worked, what did not, and why. That conclusion should rest on:

| Evidence | What is reported |
| :--- | :--- |
| **Data quality** | Missing candles, time gaps, price and volume anomalies and leakage checks. |
| **Estimation stability** | Kalman residuals, numerical stability and sensitivity to noise parameters. |
| **Training stability** | Behaviour across several random seeds, reward hacking and action collapse. |
| **Out-of-sample performance** | Net return after costs, Sharpe, Sortino, Calmar, drawdown and risk-limit breaches. |
| **Contribution of components** | Comparisons with and without Volume Profile and Kalman, and against simple baselines. |

Profitability is the ambition of the project. It is measured and reported, but falling short of it is not failure if we can explain why.

## 9. Open Questions

1. Are 1-second candles detailed enough to reveal useful structure?
2. Which profile window best describes the current market state?
3. Does Kalman filtering add value beyond the Volume Profile alone?
4. How much of the decision should the agent own, and how much the risk module?
5. Do the findings on SOL/USDT carry over to other assets, including gold?
