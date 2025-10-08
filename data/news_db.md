# `aapl_news.db` – Schema & Data Overview

## Due to the databse is too big, I store them into google drive and can be downloaded by https://drive.google.com/file/d/1SfzHhHF0Lp4CSSD7WLWyEt2oJMRP436U/view?usp=sharing, https://drive.google.com/file/d/1lZGyaKfgjX-oN1l1CYCKlx8KSlCbsyhF/view?usp=sharing
## They need to be stored in the data file.
> **Engine**: SQLite
> **Time span**: 2022-02-07 — 2025-06-23

---

## 1. `news` table

| Column                    | Type               | Description                                               | Origin / ETL notes                                                                                                                                                                              |
| ------------------------- | ------------------ | --------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `url`                     | `TEXT PRIMARY KEY` | Canonical article URL (unique key)                        | `feed[*].url`                                                                                                                                                                                   |
| `title`                   | `TEXT`             | Article headline                                          | `feed[*].title`                                                                                                                                                                                 |
| `time_published`          | `TEXT`             | UTC timestamp `YYYYMMDDTHHMMSS`                           | `feed[*].time_published`                                                                                                                                                                        |
| `authors`                 | `TEXT`             | JSON list of authors                                      | `feed[*].authors`                                                                                                                                                                               |
| `summary`                 | `TEXT`             | Alpha-Vantage short summary (1-2 sentences)               | `feed[*].summary`                                                                                                                                                                               |
| `banner_image`            | `TEXT`             | Hero image URL                                            | `feed[*].banner_image`                                                                                                                                                                          |
| `source`                  | `TEXT`             | Publisher slug                                            | `feed[*].source`                                                                                                                                                                                |
| `category_within_source`  | `TEXT`             | In-site section (`top_news`, `general`, …)                | `feed[*].category_within_source`                                                                                                                                                                |
| `source_domain`           | `TEXT`             | Domain (without protocol)                                 | `feed[*].source_domain`                                                                                                                                                                         |
| `overall_sentiment_score` | `REAL`             | Whole-article sentiment score (−1 to +1)                  | `feed[*].overall_sentiment_score`                                                                                                                                                               |
| `overall_sentiment_label` | `TEXT`             | `Bullish` / `Bearish` / `Neutral`                         | `feed[*].overall_sentiment_label`                                                                                                                                                               |
| `raw_json`                | `TEXT`             | Raw JSON blob                                       | `json.dumps(feed_item)`                                                                                                                                                                         |
| `full_text`               | `TEXT`             | **Full article text** (empty string if extraction failed) | *Extraction pipeline*<br>• `Article(url).download().parse()`<br>• On 4xx/429 ⇒ `requests.get` + `Article.set_html()` fallback<br>• Extra `sleep` for rate-limited domains (e.g. *benzinga.com*) |

| `summary_vec` | `BLOB` | **Sentence-embedding of every article’s summary** ( 384 × `float32`; empty vector if summary missing) | *Vector-building pipeline*<br>• Fallback text = `COALESCE(NULLIF(summary,''), title)`<br>• Model: **`sentence-transformers/all-mpnet-base-v2`** (English SOTA, 768 M parameters, 384-dim output)<br> Stored as raw little-endian `float32` bytes in `news.summary_vec` (column added by `add_summary_vector_column.py`)<br>• Idempotent write: script skips rows whose `summary_vec` is already populated |


### Design notes

* `raw_json` is stored verbatim for replay / re-parsing.
* `full_text` is **never `NULL`** — empty string signals missing text; simplifies `WHERE length(full_text)=0` retries.
* Only `url` is indexed; create temp indexes or migrate to an analytical DB for heavy queries.

---

## 2. `ticker_sentiment` table

| Column                   | Type   | Meaning                              | Source                               |
| ------------------------ | ------ | ------------------------------------ | ------------------------------------ |
| `url`                    | `TEXT` | Article URL (FK to `news.url`)       | —                                    |
| `ticker`                 | `TEXT` | Stock symbol (`AAPL`, `NVDA`, …)     | `feed[*].ticker_sentiment[*].ticker` |
| `relevance_score`        | `REAL` | Relevance of article to ticker (0-1) | `...relevance_score`                 |
| `ticker_sentiment_score` | `REAL` | Sentiment score for this ticker      | `...ticker_sentiment_score`          |
| `ticker_sentiment_label` | `TEXT` | Sentiment label                      | `...ticker_sentiment_label`          |

> **Primary key**: `(url, ticker)`
> **Insert policy**: `INSERT OR IGNORE` to avoid duplicates.