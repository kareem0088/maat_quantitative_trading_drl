# Risk Management Assumptions

> The limits below are **starting values**. They may be revised after experiments, with the reason recorded. They are not adjusted to make a test result pass. The full rules are defined later (tasks P08-01 to P08-10).

## 1. Principle

Risk management is a separate module that can override the agent. It checks every proposed action in **both training and evaluation**.

## 2. Initial limits

| Limit | Initial value | Measured from | When reached |
| :--- | :--- | :--- | :--- |
| Maximum drawdown | 5% | Peak equity | Trading stops and all positions are closed; no trading until a manual review. In training, the episode ends. |
| Daily loss | 1% | Equity at the start of the day, including open positions (realised and unrealised) | No new entries for the rest of the day. |

SOL/USDT trades 24/7, so there is no session open. **Proposed:** a day starts at **00:00 UTC**.

The limits were chosen while the project targeted gold. SOL is more volatile, so they are reviewed after its volatility is measured.

The values are set in `configs/risk.yaml` (`max_drawdown`, `daily_loss_limit`).

## 3. Planned controls

Position size, aggregate exposure, trade frequency, cooldown, stop-loss and take-profit, and pre-execution action shielding. Their values are to be determined.

## 4. To be determined

* Approval of 00:00 UTC as the start of the day.
* Whether reaching the daily loss limit also closes open positions.
* How the manual review after a drawdown halt is handled inside a backtest run.
