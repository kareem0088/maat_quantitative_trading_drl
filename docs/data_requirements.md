# Historical Market Data Requirements

Task: P02-01 (issue #10). Parameters live in [`configs/data.yaml`](../configs/data.yaml).

Status of each statement: **Fixed** (decided),
**Proposed** (waiting for approval) or **TBD** (no decision or information yet).

## 1. Data needs (Fixed)

| Item | Requirement |
| :--- | :--- |
| Instrument | SOL/USDT |
| Source | Binance Spot |
| Level | 1-second candles aggregated from ticks |
| Fields | All fields the platform provides |
| Period | 3 years |
| Files | One folder, 36 Parquet files, one per month |

SOL/USDT replaces gold (XAUUSD) for data availability and some similarity between the markets. The similarity is not verified.

## 2. Schema

**TBD**, to be confirmed against the files. Binance Spot candles normally provide: open time,
open, high, low, close, volume, close time, quote asset volume, number of trades, taker buy base
volume and taker buy quote volume. There is no bid or ask.

The first and last month of the period are **TBD**.

## 3. Quality thresholds (Proposed)

Percentages are measured per monthly file.

| Check | Threshold | Action |
| :--- | :--- | :--- |
| Duplicated open time | at most 0.01% | Remove identical rows; review conflicting ones |
| Invalid candles (null, price <= 0, high/low inconsistent with open/close, negative volume) | at most 0.01% | Remove; fail if exceeded |
| Missing seconds | over 60 s | Log |
| Missing seconds | over 300 s | Mark the day incomplete and review it |
| Zero volume candle | no limit | Keep |
| Monthly trades per day | over 50% from the whole-period median | Warn |

The market trades 24/7: there are no weekends, holidays or daily breaks. Exchange outages show as gaps.
Raw files are never modified.

## 4. Volume and processing

Three years at one row per second is up to about 95 million rows. Parquet size is TBD.
Files are read with Polars lazy queries, using only the needed columns, one month at a time
(see [Architecture](architecture.md), section 6).

## 5. Assumptions and verification plan

| Assumption | How it will be tested | Pass criterion |
| :--- | :--- | :--- |
| 1-second candles are enough for the Volume Profile | Compare POC and value area with a profile built from trades on a sample period | TBD |
| 3 years is enough | Coverage and market-condition review (P02-04) | TBD |

## 6. Risks

| Risk | Effect |
| :--- | :--- |
| Timestamp unit differs between files (Binance Spot dumps moved to microseconds in 2025) | Wrong times and ordering |
| No historical bid/ask | Spread and slippage must be assumed |
| Single exchange | Volume reflects Binance only |

## 7. Open items

1. Approve or change the thresholds in section 3.
2. Confirm the column names, types and timestamp unit from a sample file.
3. Confirm the first and last month.
4. Choose how candle volume is assigned to price levels.
