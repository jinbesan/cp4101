
# `AAPL_earnings_calls.db`

> **Engine:** SQLite
> **Scope:** Apple Inc. (`AAPL`) quarterly earnings-call transcripts
> **Coverage:** 2010 Q1 → 2025 Q2 (every quarter available)

---

## 1 · `transcripts_meta`

| Column     | Type   | Description                                                     |
| ---------- | ------ | --------------------------------------------------------------- |
| `symbol`   | `TEXT` | Stock ticker (`AAPL`)                                           |
| `quarter`  | `TEXT` | Fiscal quarter, e.g. `2025Q2`                                   |
| `raw_json` | `TEXT` | Entire Alpha Vantage JSON blob for that quarter (kept verbatim) |

*Primary key* : `(symbol, quarter)`
---

## 2 · `transcript_segments`

| Column      | Type      | Description                                                                          |
| ----------- | --------- | ------------------------------------------------------------------------------------ |
| `symbol`    | `TEXT`    | eg. `AAPL`                                                |
| `quarter`   | `TEXT`    | Same format as above                                                                 |
| `idx`       | `INTEGER` | Sequential index of the segment within that transcript (0-based)                     |
| `speaker`   | `TEXT`    | Name of the speaker (e.g. **Tim Cook**, **Operator**)                                |
| `title`     | `TEXT`    | Speaker’s title / role if provided                                                   |
| `content`   | `TEXT`    | Exact text of the spoken segment (full sentence / paragraph)                         |
| `sentiment` | `REAL`    | Segment-level sentiment score  (-1 … +1) — `NULL` when unavailable |

*Primary key* : `(symbol, quarter, idx)`
