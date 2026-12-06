import pandas as pd
from sqlalchemy import create_engine
engine = create_engine("mysql+pymysql://root:Start%402025@localhost/ecommerce")
for chunk in pd.read_csv("data/raw/2019-Oct.csv", chunksize=500000):
    chunk=chunk[chunk["user_id"] % 20 == 0].copy()
    chunk["event_time"]=pd.to_datetime(chunk["event_time"],utc=True).dt.tz_localize(None)
    chunk["main_category"] = chunk["category_code"].fillna("unknown").str.split(".").str[0]
    chunk.to_sql("event_raw",engine,if_exists="append",index=False)
    print("loaded a chunk")
