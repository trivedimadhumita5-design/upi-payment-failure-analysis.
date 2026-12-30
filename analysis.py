import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

df = pd.read_csv("transactions.csv", parse_dates=["txn_time"])
groups = df.groupby(["user_id", "amount"])
gap = groups.txn_time.diff().dt.total_seconds()
prev = groups.status.shift()
first = df[~((prev == "FAILED") & (gap <= 300))].copy()  # remove retries

first["evening"] = first.txn_time.dt.hour.between(19, 21)
first["failed"] = first.status == "FAILED"
print(first.groupby("evening").failed.mean())
p = chi2_contingency(pd.crosstab(first.evening, first.failed))[1]
print("p-value:", p)

first.groupby(first.txn_time.dt.hour).failed.mean().mul(100).plot(kind="bar")
plt.xlabel("Hour of day")
plt.ylabel("Failure rate (%)")
plt.tight_layout()
plt.savefig("failure_by_hour.png")
