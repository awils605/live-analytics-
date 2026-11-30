# LIVE Analytics: Engagement and Retention

An independent data science portfolio project examining livestream engagement, creator performance, and viewer retention using the KuaiLive research dataset from Kuaishou. This is not TikTok platform data and is not affiliated with TikTok or Kuaishou.

**[Launch the interactive LIVE Analytics dashboard](https://live-engagement-analytics.streamlit.app/)**

## Executive summary

Analyzed **4,909,515 viewing events**, **23,772 sampled viewers**, and **375,837 recorded likes and comments** over May 5–25, 2025 (21 days). Used DuckDB SQL, Python, statistical testing, and interactive visualizations to explore four product analytics questions.

| Research question | Main observed finding |
|---|---|
| Content category | Gaming generated the highest average watch time (163.61 seconds); other content generated the most total watch time. |
| Time of day | Average watch time and interaction volume peaked at 20:00 China Standard Time (UTC+8). |
| Creator performance | Follower count and experience were generally associated with engagement; average watch time plateaued across longer broadcast groups. |
| Viewer retention | Initial-day interaction did not consistently correspond to higher seven-day return rates. The date-adjusted logistic model found lower odds of return (OR 0.676); the first-day binary sensitivity analysis found no significant difference. |

## Methods and tools

- DuckDB SQL: relational joins, CTEs, aggregation, duplicate validation and feature preparation.
- Python, pandas and NumPy: metric engineering and exploratory analysis.
- SciPy and statsmodels: chi-square testing, sensitivity analysis, logistic regression and experimental power analysis.
- Plotly and Streamlit: interactive dashboard with six sections.
- Experimentation: proposed randomized comment-prompt A/B test; no prospective experiment was conducted.

## Explore the project

- [Analysis notebook](notebooks/LIVE_Analytics_Final.ipynb): methods, queries, aggregate results and interpretation.
- [Dashboard application](live_dashboard/app.py): interactive exploration of the saved aggregate results.
- [Dashboard setup](live_dashboard/README.md): local run instructions.

### Run the dashboard

```bash
python3 -m pip install -r live_dashboard/requirements.txt
python3 -m streamlit run live_dashboard/app.py
```

The dashboard uses aggregate CSVs and does not require the original dataset or database.

### Reproduce the analysis

1. Obtain the original KuaiLive dataset from the source below under its applicable terms.
2. Place `click.csv`, `comment.csv`, `like.csv`, `room.csv`, `streamer.csv`, and `user.csv` in a `data/` directory at the repository root.
3. Install the notebook dependencies: `python3 -m pip install -r requirements-notebook.txt`.
4. Run Jupyter from the repository root and open `notebooks/LIVE_Analytics_Final.ipynb`. Execute cells in order. The notebook creates or reuses a local DuckDB database.

Original source data, local database files and saved record-level examples are excluded from this public-facing package. Aggregate outputs are retained; the dashboard data was extracted from saved notebook results.

## Product recommendations

Explore evening scheduling, early viewer engagement, and optional context summaries for viewers joining midstream. Evaluate creator guidance using comparable content and audiences. Validate the effect of interaction prompts in a randomized experiment before making retention claims.

## Limitations

KuaiLive selected viewers who participated in all four recorded interaction types across the collection window. This active-user sample is not representative of the entire platform, and selection based on future behavior can distort retention estimates. The analyses are observational and do not establish causation. The regression adjusts for initial observation date only; its results should not be interpreted as causal effects. The A/B test is a proposal, not an executed experiment.

## Data source and attribution

- KuaiLive project: https://imgkkk574.github.io/KuaiLive/
- Dataset: https://doi.org/10.5281/zenodo.16565801
- Data dictionary: https://imgkkk574.github.io/KuaiLive/detailed_statistics.html
- Paper: Qu et al., *KuaiLive: A Real-time Interactive Dataset for Live Streaming Recommendation*. See the official project page for full citation.

The official KuaiLive project identifies its license as [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The included aggregate tables and dataset-derived outputs were created through filtering, cleaning and aggregation of KuaiLive data, and are shared under the same terms to the extent applicable. This project is intended for noncommercial educational portfolio use. Confirm the original archive's applicable terms and obtain permission from the dataset rights holders for uses outside the license. No rights to the original dataset are claimed.
