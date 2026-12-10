"""Build titanic.db (SQLite) from titanic.csv, plus a small ports table for the JOIN example."""
import sqlite3, pandas as pd
df = pd.read_csv("titanic.csv")
df.index = df.index + 1   # passenger_id starts at 1
con = sqlite3.connect("titanic.db")
df.drop(columns=["class", "who", "adult_male", "alive", "alone", "embark_town"]).to_sql("passengers", con, if_exists="replace", index_label="passenger_id")
ports = pd.DataFrame({"code": ["S", "C", "Q"], "town": ["Southampton", "Cherbourg", "Queenstown (now Cobh)"], "country": ["England", "France", "Ireland"]})
ports.to_sql("ports", con, if_exists="replace", index=False)
con.close(); print("titanic.db ready:", len(df), "passengers")
