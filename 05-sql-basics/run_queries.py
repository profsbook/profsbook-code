"""Run every query in queries.sql against titanic.db and print the results."""
import sqlite3
con = sqlite3.connect("titanic.db")
for block in open("queries.sql").read().split("\n\n"):
    title = block.strip().splitlines()[0]
    sql = "\n".join(l for l in block.strip().splitlines() if not l.startswith("--"))
    cur = con.execute(sql)
    print(f"\n{title}"); print(" | ".join(d[0] for d in cur.description))
    for row in cur.fetchall(): print(" | ".join(str(v) for v in row))
