# 05 · SQL for beginners: 10 queries every data analyst uses

Code for the ProfsBook video **"SQL for Beginners: 10 Queries Every Data Analyst Uses (Free Practice Database)"**
Video: link coming soon

A free SQLite practice database built from the Titanic passenger data (891 passengers), plus the 10 queries from the video and their real outputs.

## Run it
```bash
pip install pandas
python make_db.py        # builds titanic.db from titanic.csv
python run_queries.py    # runs all 10 queries in queries.sql
```
No server needed. You can also open `titanic.db` in the free DB Browser for SQLite and type the queries yourself.

## Tables
| Table | Rows | Columns |
|---|---|---|
| passengers | 891 | passenger_id, survived, pclass, sex, age, sibsp, parch, fare, embarked, deck |
| ports | 3 | code, town, country |

## The 10 queries
1. `SELECT ... LIMIT` look at the first rows
2. `WHERE` filter rows
3. `ORDER BY` sort
4. `COUNT`, `AVG`, `SUM` summary numbers
5. `IS NULL` missing values
6. `GROUP BY` one column
7. `GROUP BY` two columns
8. `HAVING` filter groups
9. `CASE WHEN` make your own categories
10. `JOIN` combine two tables

## Some results
| Question | Answer |
|---|---|
| Passengers / survivors | 891 / 342 |
| Missing age / missing deck | 177 / 688 |
| Survival, women vs men | 74.2% vs 18.9% |
| Survival, women in 1st class vs men in 3rd | 96.8% vs 13.5% |

## Dataset credit
Titanic data as shipped with seaborn (https://github.com/mwaskom/seaborn-data). Port names are added for the JOIN example.
