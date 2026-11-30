# LIVE Analytics | Interactive dashboard

An independent data science portfolio dashboard using aggregate results from the KuaiLive dataset (Kuaishou, not TikTok), May 5–25, 2025.

## Run locally

```bash
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

The dashboard reads the small CSV files in `data/`, so it does not require the original large database. These tables were extracted from the saved outputs of `LIVE_Analytics_Final.ipynb`; they are not raw user records. The hourly interaction ratio is recomputed from the saved hourly aggregates. The dashboard includes no synthetic experiment results. Keep the notebook and original SQL as the analytical source of truth. To refresh the dashboard after changing analysis, rerun the notebook and export the corresponding aggregate tables again.

## Source

- [KuaiLive dataset and documentation](https://imgkkk574.github.io/KuaiLive/detailed_statistics.html)
- [KuaiLive archive](https://zenodo.org/records/16565801)

The study is observational and limited to a selected sample of active users. The A/B experiment is proposed only. Review the notebook for methodological details. Check dataset redistribution terms before publishing derived aggregates publicly.
