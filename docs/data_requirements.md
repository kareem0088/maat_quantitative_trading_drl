# Historical Market Data Requirements

Task: P02-01 (issue #10). Parameters live in [`configs/data.yaml`](../configs/data.yaml).

Status of each statement: **Fixed** (decided),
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

## 2. Tick volume

The sample has no traded volume. **Proposed:** tick volume is the number of ticks in a time
block or price bin. This remains a proxy and is tested as described in section 5.

## 3. Quality thresholds (Proposed)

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

## 4. Volume and storage estimates

Rough figures from a one-month sample; they are measured properly in P02-03 and P02-04.

| Item | Estimate |
| :--- | :--- |
| Ticks per day | about 580,000 |
| Rows for 3 years | about 450 million |
| Uncompressed size for 3 years (44 bytes per row) | about 20 GB |
| Raw file and Parquet size | TBD |

### Processing approach

The full period should not be assumed to fit in memory. Data is stored as Parquet partitioned
by year and month, read with Polars lazy queries using only the needed columns and periods, and
processed one partition at a time (see [Architecture](architecture.md), section 6).

## 5. Assumptions and verification plan

| Assumption | How it will be tested | Pass criterion |
| :--- | :--- | :--- |
| CFD data approximates the real market | Compare 1-minute returns with exchange-traded gold futures over the same period, after aligning time zones | TBD |
| Tick count stands in for traded volume | Rank correlation of tick count with futures volume per minute and hour; compare POC and value area from both | TBD |
| 1 to 3 years is enough | Coverage and market-condition review (P02-04) | TBD |

The reference futures data source is **TBD**.

## 6. Risks

| Risk | Effect |
| :--- | :--- |
| Unknown source time zone | Wrong sessions, day boundaries and daily loss limit |
| Longer history not available or less dense | Smaller study period; estimates change |
| Extreme spreads | Unrealistic fills or distorted statistics |
| No reference data | The two main assumptions stay untested |

## 7. Open items

1. Approve or change the thresholds in section 3 and the tick volume definition.
2. Confirm the source time zone, session hours and export method.
3. Confirm how much history is available.
4. Measure raw and Parquet file sizes.
5. Choose the reference data source and pass criteria.
