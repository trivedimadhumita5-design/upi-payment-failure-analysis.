from getpass import getpass
import pandas as pd
from sqlalchemy import create_engine, URL

url = URL.create("mysql+pymysql", username="root", password=getpass("MySQL password: "),
                 host="localhost", database="upi")
df = pd.read_csv("transactions.csv", parse_dates=["txn_time"])
df.to_sql("transactions", create_engine(url), if_exists="append", index=False, chunksize=5000)
print("Loaded", len(df))