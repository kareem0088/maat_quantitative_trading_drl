# Methodology

> **Initial design.** This describes how the parts are *meant* to fit together. Nothing here is implemented or validated yet, and any part may change as evidence requires. Items marked *to be determined* have no decision behind them.

## 1. Idea

A Deep Reinforcement Learning agent makes trading decisions from the current state of the Volume Profile. Kalman filtering adds a statistical view of price. An independent risk module constrains what the agent can do. The central question is in [Objectives](project_objectives.md).

## 2. Data

SOL/USDT 1-second candles from Binance Spot covering 3 years, in 36 monthly Parquet files. Volume is **traded volume** on that exchange. There is no historical bid/ask.

## 3. Volume Profile: the structural view

Traded volume is aggregated by price to find:

* the Point of Control (POC) and value area,
* High and Low Volume Nodes (HVN, LVN),
* acceptance or rejection outside the value area,
* value migration between periods.

To be determined: the profile window (session, rolling, multi-timeframe or other), price bin size, value area share and how the volume of a candle is assigned to price levels.

## 4. Kalman filtering: the statistical view

A state-space model estimates the latent price, trend and uncertainty; velocity, acceleration and innovations are candidates for features. The model design and its noise parameters are to be determined. Kalman filtering is kept only if it proves useful.

## 5. Combining the two views

Value area and volume nodes (structural) and Kalman estimates (statistical) together define adaptive upper and lower boundaries of the current price range. **How** they are combined is a research question.

## 6. Reinforcement learning formulation

| Element | Current design |
| :--- | :--- |
| Observation | Feature vector (Volume Profile, Kalman, market state and other features) plus portfolio state |
| Action | Discrete action space (task P06-03). Its contents (entry, exit and waiting only, or also size, stop and target) are to be determined |
| Reward | To be determined |
| Environment | Simulates fills, assumed spread and costs, and keeps the portfolio |
| Risk | Approves, reduces or blocks each proposed action, in training and evaluation |
| Algorithm | PPO first; Recurrent PPO or others as findings require |
| Episode end | Includes reaching the maximum drawdown limit; other conditions to be determined |
| Decision frequency | Every second or at the close of a longer bar, to be determined |

One step: features → agent proposes an action → risk check → environment executes → portfolio update, reward and next observation.

## 7. Evaluation

Chronological splits and walk-forward evaluation, no lookahead, test data untouched until evaluation, several random seeds, costs included, and comparisons with simple baselines and without Volume Profile or Kalman. The success criteria are in [Objectives](project_objectives.md).
