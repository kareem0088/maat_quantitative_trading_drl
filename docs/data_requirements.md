# Historical Market Data Requirements

Task: P02-01 (issue #10). Parameters live in [`configs/data.yaml`](../configs/data.yaml).

Status of each statement: **Fixed** (decided), **Observed** (measured on the sample),
**Proposed** (waiting for approval) or **TBD** (no decision or information yet).

## 1. Data needs (Fixed)

| Item | Requirement |
| :--- | :--- |
| Instrument | XAUUSD (gold CFD) |
| Level | Tick |
| Period | 1 to 3 years: the longest available, up to 3 |
| Required fields | `time`, `bid`, `ask`, tick volume |
| Optional fields | `last`, `flags` |
| Precision | Milliseconds or better |
| Time zone | Stored in UTC |

The source time zone is **TBD**. No timestamp is converted until it is confirmed.

## 2. Sample profile (Observed)

One sample, 2026-06-25 15:43:50.015 to 2026-07-24 22:59:59.919 in source time.
It does not show that longer history is available or behaves the same way.

| Measure | Value |
| :--- | :--- |
| Rows | 12,517,295 |
| Trading days | 22 (the first one is partial) |
| Columns | `time` (text), `bid`, `ask`, `last` (float), `volume`, `flags` (integer) |
| Order | Time is non-decreasing |
| Null values, `bid` or `ask` <= 0, `ask < bid` | 0 |
| `last` and `volume` | 0 in every row |
| `flags` values | 1158: 8,041,723; 1154: 2,257,153; 1028: 2,218,403; 134: 15; 4: 1 |
| Fully duplicated rows | 30 |
| Repeated timestamps | 106,308 (0.85%) |
| `ask = bid` | 205,648 (1.64%) |
| Spread: median / 99% / 99.9% / max | 0.23 / 0.61 / 1.64 / 65.93 |
| Gaps over 60 s | 22: 21 between trading days, 1 inside a session (3 min 21 s, 2026-07-24) |

The `time` column must be parsed to a timestamp with millisecond precision before processing.

### Sessions in the sample (source time)

* Daily break: about 23:00 to 01:00.
* Weekend: Friday about 23:00 to Monday 01:00.
* 2026-07-03 ended early, at 20:00.

The break times and a holiday calendar are **TBD** until the source time zone and session
hours are confirmed.

## 3. Tick volume

The sample has no traded volume. **Proposed:** tick volume is the number of ticks in a time
block or price bin. This remains a proxy and is tested as described in section 6.

## 4. Quality thresholds (Proposed)

Percentages are measured per monthly partition.

| Check | Threshold | Action |
| :--- | :--- | :--- |
| Fully duplicated rows | at most 0.01% | Remove; fail if exceeded |
| Invalid ticks (null, price <= 0, `ask < bid`) | at most 0.01% | Remove; fail if exceeded |
| Repeated timestamps | no limit | Keep, in source order |
| Gap inside a session | over 60 s | Log |
| Gap inside a session | over 300 s | Mark the day incomplete and review it |
| Daily break, weekend, holiday | not a gap | Follow the session calendar |
| `ask = bid` | no limit | Flag and keep |
| Spread | above 2.00 | Flag and keep |
| Monthly median spread or ticks per day | over 50% from the whole-period median | Warn |

Raw files are never modified; removals and flags apply to processed data only.

## 5. Volume and storage estimates

Ticks per day is the average of the 21 full or shortened days after the partial first day:
about **582,000**. The yearly figures assume 259 trading days a year and the same density in
every month, which one month cannot confirm.

| Period | Rows | Typed columns in memory, uncompressed (44 bytes per row) |
| :--- | :--- | :--- |
| Sample | 12.5 million | 0.55 GB |
| 1 year | about 151 million | about 6.6 GB |
| 3 years | about 452 million | about 19.9 GB |

* Raw file size: **TBD**.
* Parquet size: **TBD**, to be measured on the sample.

### Processing approach

The full period should not be assumed to fit in memory. Data is stored as Parquet partitioned
by year and month, read with Polars lazy queries using only the needed columns and periods, and
processed one partition at a time (see [Architecture](architecture.md), section 6).

## 6. Assumptions and verification plan

| Assumption | How it will be tested | Pass criterion |
| :--- | :--- | :--- |
| CFD data approximates the real market | Compare 1-minute returns with exchange-traded gold futures over the same period, after aligning time zones | TBD |
| Tick count stands in for traded volume | Rank correlation of tick count with futures volume per minute and hour; compare POC and value area from both | TBD |
| 1 to 3 years is enough | Coverage and market-condition review (P02-04) | TBD |

The reference futures data source is **TBD**.

## 7. Risks

| Risk | Effect |
| :--- | :--- |
| Unknown source time zone | Wrong sessions, day boundaries and daily loss limit |
| Longer history not available or less dense | Smaller study period; estimates change |
| Extreme spreads (max 65.93 in the sample) | Unrealistic fills or distorted statistics |
| No reference data | The two main assumptions stay untested |

## 8. Open items

1. Approve or change the thresholds in section 4 and the tick volume definition.
2. Confirm the source time zone, session hours and export method.
3. Confirm how much history is available.
4. Measure raw and Parquet file sizes.
5. Choose the reference data source and pass criteria.
