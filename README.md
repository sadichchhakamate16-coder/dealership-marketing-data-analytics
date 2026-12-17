# Dealership Marketing Analytics (simulated data)
Self-project. All data and spend figures are simulated; this is not Hyundai data.

- `Hyundai_Marketing_Analytics_v3.xlsx`: summary, funnel, attribution, ROAS, cohorts, z-test, data checks. 63 future-dated rows are kept on a separate sheet.
- `queries.sql`: funnel, attribution and cohort queries (SQLite).
- `lead_scoring.py`: logistic regression lead score. Run `pip install pandas openpyxl scikit-learn`, then `python lead_scoring.py`.

| Score (test: leads from Jul to 18 Sep 2026) | AUC | Deliveries in top 20% |
|---|---|---|
| At enquiry | 0.71 | 39% |
| After test drive | 0.81 | 53% |

Limits: results show the method only. The after-test-drive score uses information not available at enquiry.
