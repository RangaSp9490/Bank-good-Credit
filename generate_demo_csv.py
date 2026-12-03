"""Create synthetic, clearly labelled demo inputs for the GoodCredit notebook."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
out_dir = Path(__file__).parent / "data"
out_dir.mkdir(exist_ok=True)
n_customers = 240
customer_no = np.arange(1000001, 1000001 + n_customers).astype(str)
risk = rng.normal(size=n_customers)
bad_label = (risk + rng.normal(0, 0.9, n_customers) > 0.65).astype(int)
snapshot = pd.Timestamp("2025-12-31")

demographics = pd.DataFrame({
    "dt_opened": snapshot - pd.to_timedelta(rng.integers(0, 365, n_customers), unit="D"),
    "customer_no": customer_no, "entry_time": snapshot, "Bad_label": bad_label,
})
for i in range(1, 80):
    demographics[f"feature_{i}"] = rng.normal(0, 1, n_customers)
demographics["feature_1"] = risk + rng.normal(0, 0.35, n_customers)
demographics["feature_2"] = bad_label + rng.normal(0, 0.5, n_customers)

account_rows = []
for customer, customer_risk in zip(customer_no, risk):
    for _ in range(int(rng.integers(1, 4))):
        opened = snapshot - pd.Timedelta(days=int(rng.integers(180, 2200)))
        limit = float(rng.integers(20000, 150000))
        balance = max(0.0, limit * (0.35 + 0.18 * customer_risk + rng.normal(0, 0.12)))
        account_rows.append({
            "dt_opened": snapshot, "customer_no": customer, "upload_dt": snapshot,
            "acct_type": rng.choice(["credit_card", "personal_loan", "auto_loan"]),
            "owner_indic": rng.choice(["primary", "joint"]), "opened_dt": opened,
            "last_paymt_dt": snapshot - pd.Timedelta(days=int(rng.integers(1, 180))),
            "closed_dt": pd.NaT, "reporting_dt": snapshot,
            "high_credit_amt": limit, "cur_balance_amt": balance,
            "amt_past_due": max(0.0, customer_risk * 4000 + rng.normal(500, 800)),
            "paymenthistory1": rng.integers(0, 10), "paymenthistory2": rng.integers(0, 10),
            "paymt_str_dt": opened, "paymt_end_dt": snapshot, "creditlimit": limit,
            "cashlimit": limit * 0.25, "rateofinterest": rng.uniform(8, 28),
            "paymentfrequency": "monthly",
            "actualpaymentamount": max(100.0, balance * 0.08 + rng.normal(0, 100)),
        })
account = pd.DataFrame(account_rows)

enquiry_rows = []
for customer, customer_risk in zip(customer_no, risk):
    for _ in range(int(rng.integers(0, 5))):
        enquiry_rows.append({
            "dt_opened": snapshot, "customer_no": customer, "upload_dt": snapshot,
            "enquiry_dt": snapshot - pd.Timedelta(days=int(rng.integers(0, 500))),
            "enq_purpose": rng.choice(["credit_card", "loan", "mortgage", "vehicle"]),
            "enq_amt": max(1000.0, 25000 + customer_risk * 8000 + rng.normal(0, 5000)),
        })
enquiry = pd.DataFrame(enquiry_rows)

demographics.to_csv(out_dir / "Cust_Demographics.csv", index=False)
account.to_csv(out_dir / "Cust_Account.csv", index=False)
enquiry.to_csv(out_dir / "Cust_Enquiry.csv", index=False)
print(f"Created synthetic demo CSVs in {out_dir.resolve()}")
