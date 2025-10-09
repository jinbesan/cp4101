
# `us_macro_2020_2025.db`

> **Engine:** SQLite
> **Coverage:** U.S. macro-economic time-series, **2020-01-01 → 2025-12-31**

---

## 1 · `macro_data` table

| Column      | Type   | Description                                          |
| ----------- | ------ | ---------------------------------------------------- |
| `indicator` | `TEXT` | Series identifier (see list below)                   |
| `date`      | `TEXT` | Observation date `YYYY-MM-DD` (monthly or quarterly) |
| `value`     | `REAL` | Numeric value                                        |

*Primary key* : **(`indicator`, `date`)**

### Indicators included

| `indicator` value      | Alpha Vantage endpoint | Notes / periodicity                           |
| ---------------------- | ---------------------- | --------------------------------------------- |
| `REAL_GDP`             | `REAL_GDP`             | *Quarterly – Billions of chained 2012 USD*    |
| `REAL_GDP_PER_CAPITA`  | `REAL_GDP_PER_CAPITA`  | *Quarterly – Chained 2012 USD*                |
| `TREASURY_YIELD_10Y`   | `TREASURY_YIELD`       | *Daily – 10-year constant-maturity yield (%)* |
| `FED_FUNDS_RATE`       | `FEDERAL_FUNDS_RATE`   | *Daily – Upper target (%)*                    |
| `CPI`                  | `CPI`                  | *Monthly – Index (1982-84 = 100)*             |
| `INFLATION`            | `INFLATION`            | *Monthly – Year-over-year % CPI growth*       |
| `RETAIL_SALES`         | `RETAIL_SALES`         | *Monthly – Billions USD (seasonally adj.)*    |
| `DURABLE_GOODS_ORDERS` | `DURABLE_GOODS`        | *Monthly – New orders, billions USD*          |
| `UNEMPLOYMENT_RATE`    | `UNEMPLOYMENT`         | *Monthly – %*                                 |
| `NONFARM_PAYROLL`      | `NONFARM_PAYROLL`      | *Monthly – Thousands of jobs (change)*        |

---
