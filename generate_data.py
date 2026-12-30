import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 100_000

df = pd.DataFrame({
    "user_id": [f"U{i:04d}" for i in rng.integers(1, 5001, n)],
    "txn_time": pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 180*86400, n), unit="s"),
    "amount": rng.lognormal(6, 1, n).round(2),
    "bank": rng.choice(["Bank A", "Bank B", "Bank C", "Bank D"], n, p=[.4, .3, .2, .1]),
    "payment_app": rng.choice(["App X", "App Y", "App Z"], n),
})

# Base failure rate differs by bank
base = df.bank.map({"Bank A": .04, "Bank B": .05, "Bank C": .06, "Bank D": .08}).to_numpy()
failed = rng.random(n) < base
reason = rng.choice(["Bank timeout", "Low balance", "Wrong PIN", "Network", "Other"],
                    n, p=[.30, .32, .22, .11, .05])

# Extra bank timeouts from 7 pm to 10 pm
spike = df.txn_time.dt.hour.between(19, 21).to_numpy() & (rng.random(n) < .06)
failed = failed | spike
reason[spike] = "Bank timeout"

df["status"] = np.where(failed, "FAILED", "SUCCESS")
df["failure_reason"] = np.where(failed, reason, "")

# 75% of failed payments are retried within 5 minutes
retry = df[failed].sample(frac=.75, random_state=1).copy()
retry["txn_time"] += pd.to_timedelta(rng.integers(30, 300, len(retry)), unit="s")
ok = rng.random(len(retry)) > .23
retry.loc[ok, "status"] = "SUCCESS"
retry.loc[ok, "failure_reason"] = ""

df = pd.concat([df, retry]).sort_values("txn_time").reset_index(drop=True)
df.insert(0, "txn_id", [f"T{i:06d}" for i in range(1, len(df) + 1)])
df.to_csv("transactions.csv", index=False)

print(len(df))
print(df.status.value_counts())