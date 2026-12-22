# TRPData Codebook & Scope Disclosure (v3.0)

- **Interactive Explorer:** https://trpdata.com
- **Dataset Hub:** https://trpdata.com/dataset
- **Methodology & FAQs:** https://trpdata.com/methodology
- **Open Companion Repository:** https://github.com/lorem111/trpdata-corpus
- **Release Date:** 2026-12-22

## 1. Population Definition

TRPData aggregates coded assertions and prescribed practices extracted from **10,266 qualifying historical posts** submitted to `r/TheRedPill` between **2013 and 2026** that reached a **score of >=100 upvotes**.

Across those 10,266 posts, item-level extraction produced **70,465 discrete coded items**, mapped onto a two-tier taxonomy:

- **89 parent themes:** 45 descriptive *belief* themes (`B01`–`B46`) and 44 prescriptive *method* themes (`M01`–`M45`), organized into 18 analytical categories.
- **322 leaf tags:** 178 belief leaf tags and 144 method leaf tags beneath parent themes.
- **Coverage:** 32,233 items (45.7%) resolve to a specific leaf tag, 24,277 items resolve to a parent theme only (80.2% of all items map to at least a parent theme), 13,951 items (19.8%) are retained in the explicit uncategorized (`"none"`) residual, and 4 records are missing labels.

## 2. Included Files

| File | Description |
| --- | --- |
| `trpdata-summary.json` | Full structured aggregate statistics for all 89 parent themes, 322 leaf tags, and corpus-level coverage counters. |
| `themes.csv` | Flat UTF-8 CSV of all 89 parent themes ranked by `log10(upvotes)` weight, with `pct_of_posts`, annual counts (`y2013`–`y2026`), definitions, and canonical `trpdata.com` URLs. |
| `CODEBOOK.md` | Population definition, column definitions, methodological caveats, and reproducibility scope. |
| `CITATION.cff` | Machine-readable Citation File Format (v1.2.0) metadata. |

## 3. Column Reference (`themes.csv`)

- `rank` (int): 1-based rank among all 89 parent themes ordered by descending `weight`.
- `id` (string): Stable taxonomy identifier (`B01`–`B46` beliefs, `M01`–`M45` methods).
- `slug` (string): URL slug corresponding to `https://trpdata.com/theme/{slug}`.
- `name` (string): Short descriptive label for the theme.
- `kind` (string): `belief` (descriptive claim) or `method` (prescribed practice).
- `category` (string): One of 18 analytical category groupings.
- `posts` (int): Distinct qualifying posts (>=100 score) mentioning this theme (counted at most once per post).
- `pct_of_posts` (float): `posts / 10266 * 100`, percentage of the qualifying post population.
- `items` (int): Extracted item assignments mapped to this theme. Note: an item may carry more than one tag, so summing `items` across themes can exceed 70,465.
- `weight` (float): Primary ranking metric, equal to `sum(log10(score))` across matching qualifying posts.
- `weight_share_pct` (float): Theme `weight` as a percentage of total parent-theme weight (124,990.4).
- `score_sum` (int): Sum of raw upvote scores across matching qualifying posts.
- `leaf_count` (int): Number of child leaf tags beneath this parent theme.
- `origin` (string): Taxonomy authoring pass tag (`v1`, `v2`, etc.).
- `definition` (string): Concise analytical definition of the theme.
- `y2013`–`y2026` (int): Annual matching post counts in each calendar year.
- `url` (string): Canonical theme detail page on `trpdata.com`.

## 4. Key Methodological Caveats

1. **Popularity selection floor (>=100 upvotes):** Qualifying posts represent high-visibility, positively endorsed threads rather than a random sample of all submissions, comments, or downvoted dissent.
2. **September 2018 Reddit quarantine discontinuity:** Reddit quarantined `r/TheRedPill` in September 2018, materially reducing traffic, search discovery, and submission volume. Post-2018 annual counts (and especially small-`n` totals in 2024–2026) reflect platform intervention alongside any organic community shift.
3. **Descriptive scope (non-endorsement):** All entries summarize what community posters *asserted or advised*. Upvotes measure intra-community resonance inside one subreddit, not empirical validity or real-world prevalence.
4. **Weighting metric:** Summing `log10(upvotes)` gives 2.0 to a 100-upvote post, 3.0 to a 1,000-upvote post, and 4.0 to a 10,000-upvote post, preventing isolated viral outliers from dominating recurring discourse.

## 5. Chart Reproducibility vs. Corpus Reproducibility

To avoid overclaiming, this release distinguishes two levels of reproducibility:

- **Full chart & aggregate reproducibility (included):** Every headline count, ranking table, percentage, annual share trend, SVG chart, and empirical report on `trpdata.com` can be independently verified and regenerated directly from `trpdata-summary.json` and `themes.csv`.
- **Raw-text corpus reproducibility (not redistributed):** No raw Reddit post bodies, comment threads, or author usernames are distributed here. Independent re-coding from raw text requires obtaining the original historical `r/TheRedPill` archive separately and applying the taxonomy definitions published here and on `https://trpdata.com/methodology`.
