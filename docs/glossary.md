# Glossary

| Term | Meaning |
| :--- | :--- |
| **Tick** | A single price update or trade in the market data. |
| **1-second candle** | Open, high, low, close and volume of one second. The project's input data. |
| **Bid** | The price at which one can sell. |
| **Ask** | The price at which one can buy. |
| **Spread** | Ask minus bid. |
| **SOL/USDT** | Solana priced in Tether, traded on Binance Spot. The project's market. |
| **Traded volume** | The quantity bought and sold in an interval on the exchange. |
| **Taker buy volume** | The part of traded volume where the buyer was the aggressor. |
| **Volume Profile** | The distribution of volume (here traded volume) across price levels over a window. |
| **POC** (Point of Control) | The price level with the most volume in the profile. |
| **Value area** | The price range around the POC holding a chosen share of the volume. The share is to be determined. |
| **VAH / VAL** | Upper and lower edges of the value area. |
| **HVN** (High Volume Node) | A price zone where volume is concentrated. |
| **LVN** (Low Volume Node) | A price zone with little volume. |
| **Kalman filter** | A recursive estimator of a hidden state from noisy observations. |
| **Innovation** | The difference between an observation and the filter's prediction of it, before the update. |
| **Equity** | Account value including open positions. |
| **Drawdown** | The fall of equity from its peak. |
| **Daily loss** | The fall of equity from its value at the start of the day, which begins at 00:00 UTC (proposed). |
| **Regime** | A period with a characteristic market behaviour, for example trending or ranging. |
| **Walk-forward** | Repeatedly training on a period and testing on the period that follows it, moving forward in time. |
| **Out-of-sample** | Data not used for training or tuning. |
| **Episode** | One run of the RL environment from reset to termination. |
| **PPO** | Proximal Policy Optimization, the starting RL algorithm. |
