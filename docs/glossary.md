# Glossary

| Term | Meaning |
| :--- | :--- |
| **Tick** | A single price update in the market data. |
| **Bid** | The price at which one can sell. |
| **Ask** | The price at which one can buy. |
| **Spread** | Ask minus bid. |
| **CFD** | Contract for difference. The project's gold data is CFD data. |
| **Tick volume** | The number of price updates in an interval. Used here as a proxy for traded volume. |
| **Volume Profile** | The distribution of volume (here tick volume) across price levels over a window. |
| **POC** (Point of Control) | The price level with the most volume in the profile. |
| **Value area** | The price range around the POC holding a chosen share of the volume. The share is to be determined. |
| **VAH / VAL** | Upper and lower edges of the value area. |
| **HVN** (High Volume Node) | A price zone where volume is concentrated. |
| **LVN** (Low Volume Node) | A price zone with little volume. |
| **Kalman filter** | A recursive estimator of a hidden state from noisy observations. |
| **Innovation** | The difference between an observation and the filter's prediction of it, before the update. |
| **Equity** | Account value including open positions. |
| **Drawdown** | The fall of equity from its peak. |
| **Daily loss** | The fall of equity from its value at the start of the day, which begins at the gold session open. |
| **Regime** | A period with a characteristic market behaviour, for example trending or ranging. |
| **Walk-forward** | Repeatedly training on a period and testing on the period that follows it, moving forward in time. |
| **Out-of-sample** | Data not used for training or tuning. |
| **Episode** | One run of the RL environment from reset to termination. |
| **PPO** | Proximal Policy Optimization, the starting RL algorithm. |
