"""Lead scoring on SIMULATED dealership data. Run: python lead_scoring.py"""
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

df = pd.read_excel("Hyundai_Marketing_Analytics_v3.xlsx", sheet_name="Data")
# keep leads at least 90 days old, so each had time to convert
old = df[df["Date"] <= pd.Timestamp("2026-12-17") - pd.Timedelta(days=90)]
train, test = old[old["Date"] < "2026-07-01"], old[old["Date"] >= "2026-07-01"]
print(f"Train {len(train)} leads, test {len(test)} leads")

for name, cols in [("At enquiry", ["Lead Source", "Area", "Model"]),
                   ("After test drive", ["Lead Source", "Area", "Model", "Test Drive"])]:
    X = pd.get_dummies(df[cols]).astype(float)
    model = LogisticRegression(max_iter=1000).fit(X.loc[train.index], train["Delivered"])
    p = pd.Series(model.predict_proba(X.loc[test.index])[:, 1], index=test.index)
    top = p.sort_values(ascending=False, kind="stable").head(round(len(p) * 0.2)).index
    share = test.loc[top, "Delivered"].sum() / test["Delivered"].sum()
    print(f"{name}: AUC {roc_auc_score(test['Delivered'], p):.2f}; top 20% of leads hold {share:.0%} of deliveries")
    df[f"Score {name}"] = (model.predict_proba(X)[:, 1] * 100).round(1)

df.sort_values("Score At enquiry", ascending=False).to_csv("scored_leads.csv", index=False)
