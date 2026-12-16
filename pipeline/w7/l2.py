"""L2, Thu 24 Dec: SQL for Beginners: 10 Queries Every Data Analyst Uses (Free Practice Database)."""
SAY = [("SQL", "sequel"), ("SQLite", "sequel lite"), ("GROUP BY", "group by"), ("ORDER BY", "order by"), ("CASE WHEN", "case when"),
       ("96.8", "ninety six point eight"), ("13.5", "thirteen point five"), ("74.2", "seventy four point two"), ("18.9", "eighteen point nine"),
       ("29.7", "twenty nine point seven"), ("55.4", "fifty five point four"), ("titanic.db", "titanic dot D B"), ("DESC", "desk"),
       ("AVG", "average"), ("pclass", "P class"), ("sibsp", "sib S P"), ("parch", "parch"), ("100.0", "one hundred point zero"), ("84.15", "84"), ("PostgreSQL", "Postgres Q L"), ("BigQuery", "Big Query")]
F = "queries.sql"
def code(*lines, hl=None): return {"type": "code", "file": F, "lines": list(lines), "hl": hl or [], "size": 34}
def tab(cols, rows, widths=None, hl=None, step=0.2): return {"type": "table", "cols": cols, "rows": rows, "widths": widths, "hl": hl or [], "step": step}

Q7 = [["1", "female", "96.8%"], ["1", "male", "36.9%"], ["2", "female", "92.1%"], ["2", "male", "15.7%"], ["3", "female", "50.0%"], ["3", "male", "13.5%"]]
SCENES = [
dict(title="One line of SQL", lines=[
 ("With one line of SQL, I found that 96.8 percent of women in first class survived the Titanic, but only 13.5 percent of men in third class did.", tab(["class", "sex", "survived"], Q7, [260, 360, 360], hl=[0, 5], step=0.15)),
 ("SQL is the skill that shows up in almost every data analyst job ad.", {"type": "big", "text": [("SQL for beginners", "white"), ("10 queries", "teal")], "pill": "free practice database"}),
 ("In this video, I'll teach you the 10 queries I use most, on a real dataset, from the very first line.", None),
 ("You can download the practice database for free and type along. No server, no installation headaches.", None),
]),
dict(title="What SQL is", lines=[
 ("SQL stands for Structured Query Language. It's how you ask questions to data stored in tables.", {"type": "big", "text": [("SQL =", "white"), ("Structured Query Language", "teal")]}),
 ("A table is like a spreadsheet: every row is one record, and every column is one piece of information about it.", tab(["passenger_id", "sex", "age", "survived"], [["1", "male", "22", "0"], ["2", "female", "38", "1"], ["3", "female", "26", "1"]], [380, 300, 240, 300])),
 ("Our database has two tables. The passengers table has 891 rows, one for each passenger in the Titanic dataset, with columns like age, sex, class, fare and whether they survived.", tab(["table", "rows", "columns"], [["passengers", "891", "passenger_id, survived, pclass, sex, age, fare, ..."], ["ports", "3", "code, town, country"]], [320, 180, 900])),
 ("The ports table has 3 rows, one for each port where passengers got on the ship.", None),
 ("And don't worry if you've never written code before. SQL reads almost like English, which is why it's often the first language data analysts learn.", None),
 ("To follow along, download titanic.db from the link in the description and open it in DB Browser for SQLite. It's free. Click Execute SQL, and you're ready.", {"type": "steps", "items": ["Download titanic.db", "Open in DB Browser for SQLite", "Execute SQL"]}),
]),
dict(title="1. SELECT and LIMIT", lines=[
 ("The first thing I do with any table is look at it.", {"type": "big", "text": [("Query 1", "teal"), ("SELECT and LIMIT", "white")]}),
 ("SELECT star FROM passengers LIMIT 5. The star means all columns, and LIMIT 5 means only the first five rows.", code("SELECT * FROM passengers LIMIT 5;")),
 ("Already we learn something. The deck column says None for most rows. That means the value is missing. Remember that, it comes back in query 5.", tab(["id", "survived", "pclass", "sex", "age", "fare", "deck"], [["1", "0", "3", "male", "22", "7.25", "None"], ["2", "1", "1", "female", "38", "71.28", "C"], ["3", "1", "3", "female", "26", "7.93", "None"], ["4", "1", "1", "female", "35", "53.10", "C"], ["5", "0", "3", "male", "35", "8.05", "None"]], [120, 190, 170, 200, 130, 170, 170], step=0.15)),
]),
dict(title="2. WHERE", lines=[
 ("Now let's ask a real question. Which children under 10 were travelling in first class?", {"type": "big", "text": [("Query 2", "teal"), ("WHERE", "white")]}),
 ("I select only the columns I need, then add WHERE age is less than 10 AND pclass equals 1.", code("SELECT passenger_id, sex, age, fare", "FROM passengers", "WHERE age < 10 AND pclass = 1;", hl=[2])),
 ("Only three passengers. WHERE filters rows. AND means both conditions must be true. You can also use OR when either one is enough.", tab(["passenger_id", "sex", "age", "fare"], [["298", "female", "2", "151.55"], ["306", "male", "0.92", "151.55"], ["446", "male", "4", "81.86"]], [360, 300, 240, 300])),
]),
dict(title="3. ORDER BY", lines=[
 ("Who paid the most? ORDER BY fare DESC sorts from highest to lowest. DESC means descending. Without it, SQL sorts from lowest to highest.", code("SELECT passenger_id, pclass, fare", "FROM passengers", "ORDER BY fare DESC", "LIMIT 5;", hl=[2])),
 ("The highest fare was about 512 pounds, and three passengers paid it. All in first class.", tab(["passenger_id", "pclass", "fare"], [["259", "1", "512.33"], ["680", "1", "512.33"], ["738", "1", "512.33"], ["28", "1", "263.00"], ["89", "1", "263.00"]], [360, 260, 300], hl=[0, 1, 2])),
]),
dict(title="4. COUNT, AVG, SUM", lines=[
 ("Now some summary numbers, all in one query. COUNT star counts the rows. AVG gives the average. SUM adds things up. And ROUND keeps the numbers tidy.", code("SELECT COUNT(*) AS passengers,", "       ROUND(AVG(age), 1) AS avg_age,", "       ROUND(AVG(fare), 2) AS avg_fare,", "       SUM(survived) AS survivors", "FROM passengers;")),
 ("There are 891 passengers. The average age is 29.7 and the average fare is about 32.", tab(["passengers", "avg_age", "avg_fare", "survivors"], [["891", "29.7", "32.2", "342"]], [320, 260, 280, 280])),
 ("Because survived is 1 for yes and 0 for no, SUM of survived counts the survivors: 342.", {"type": "number", "value": "342", "label": "survivors = SUM(survived)", "col": "teal"}),
]),
dict(title="5. Missing values", lines=[
 ("Here's something beginners miss. COUNT star counts every row, but COUNT of a column only counts the rows where that column isn't empty.", code("SELECT COUNT(*) - COUNT(age)  AS missing_age,", "       COUNT(*) - COUNT(deck) AS missing_deck", "FROM passengers;")),
 ("So COUNT star minus COUNT age gives the number of missing ages.", None),
 ("177 passengers have no age, and 688 have no deck. Always check this before you calculate an average, because SQL quietly skips missing values.", {"type": "bars", "rows": [("missing deck", 688, "coral"), ("missing age", 177, "amber")], "max": 891, "fmt": "{:g} of 891"}),
]),
dict(title="6. GROUP BY", lines=[
 ("This is the query I use most. GROUP BY splits the rows into groups and runs the summary for each group.", {"type": "big", "text": [("Query 6", "teal"), ("GROUP BY", "white")], "pill": "the one I use most"}),
 ("Here I group by sex and take the average of survived, times 100, to get a percentage.", code("SELECT sex, COUNT(*) AS passengers,", "       ROUND(100.0 * AVG(survived), 1) AS survival_pct", "FROM passengers", "GROUP BY sex;", hl=[3])),
 ("74.2 percent of women survived, and 18.9 percent of men. That's the women and children first rule, showing up in the data.", {"type": "bars", "rows": [("female (314)", 74.2, "teal"), ("male (577)", 18.9, "coral")], "max": 100, "fmt": "{:g}% survived"}),
]),
dict(title="7. GROUP BY two columns", lines=[
 ("You can group by more than one column. Group by class and sex, and you get six groups.", code("SELECT pclass, sex,", "       ROUND(100.0 * AVG(survived), 1) AS survival_pct", "FROM passengers", "GROUP BY pclass, sex", "ORDER BY pclass, sex;", hl=[3])),
 ("This is the number from the start of the video. Women in first class: 96.8 percent survived. Men in third class: 13.5 percent.", tab(["class", "sex", "survived"], Q7, [260, 360, 360], hl=[0, 5], step=0.15)),
 ("Grouping by two columns shows a pattern you'd miss with one.", None),
]),
dict(title="8. HAVING", lines=[
 ("What if you only want big groups? You can't use WHERE for that, because WHERE works on rows before grouping. HAVING works on groups after grouping.", code("SELECT deck, COUNT(*) AS passengers", "FROM passengers", "WHERE deck IS NOT NULL", "GROUP BY deck", "HAVING COUNT(*) >= 30", "ORDER BY passengers DESC;", hl=[4])),
 ("Here I count passengers per deck and keep only decks with at least 30 known passengers.", {"type": "bars", "rows": [("Deck C", 59), ("Deck B", 47), ("Deck D", 33), ("Deck E", 32)], "max": 70, "fmt": "{:g}"}),
 ("A good way to remember it: WHERE filters rows, HAVING filters groups.", {"type": "big", "text": [("WHERE filters rows", "white"), ("HAVING filters groups", "teal")]}),
]),
dict(title="9. CASE WHEN", lines=[
 ("Sometimes the category you need isn't in the data, so you make it. CASE WHEN works like an if statement.", code("SELECT CASE WHEN age IS NULL THEN 'unknown'", "            WHEN age < 18 THEN 'child'", "            WHEN age < 60 THEN 'adult'", "            ELSE 'senior' END AS age_group,", "       ROUND(100.0 * AVG(survived), 1) AS survival_pct", "FROM passengers GROUP BY age_group;")),
 ("When age is missing, call it unknown. When age is under 18, child. Under 60, adult. Otherwise, senior.", None),
 ("Children had the best survival rate, 54 percent.", {"type": "bars", "rows": [("child", 54.0, "teal"), ("adult", 38.6, "amber"), ("unknown", 29.4, "muted"), ("senior", 26.9, "coral")], "max": 70, "fmt": "{:g}%"}),
 ("Notice the unknown group too. Passengers with no recorded age survived less often, which tells you the missing values aren't random.", None),
]),
dict(title="10. JOIN", lines=[
 ("The last one is JOIN, which combines two tables. The passengers table only stores a letter for the port: S, C or Q. The ports table has the full names. JOIN matches them using that letter.", code("SELECT ports.town, COUNT(*) AS passengers,", "       ROUND(100.0 * AVG(survived), 1) AS survival_pct", "FROM passengers", "JOIN ports ON passengers.embarked = ports.code", "GROUP BY ports.town;", hl=[3])),
 ("Most passengers got on at Southampton, but those from Cherbourg in France survived most often, 55.4 percent.", tab(["town", "passengers", "survived"], [["Southampton", "644", "33.7%"], ["Cherbourg", "168", "55.4%"], ["Queenstown (now Cobh)", "77", "39.0%"]], [560, 300, 300], hl=[1])),
 ("Two rows have no port at all, so they drop out of the join. That's normal for an inner join, and worth knowing.", {"type": "number", "value": "889", "label": "passengers after the join (2 had no port)", "col": "amber"}),
]),
dict(title="The order SQL runs in", lines=[
 ("One last tip that confuses a lot of beginners. You write SELECT first, but SQL runs FROM first.", {"type": "steps", "items": ["FROM", "WHERE", "GROUP BY", "HAVING", "SELECT", "ORDER BY"], "size": 34}),
 ("Then WHERE, then GROUP BY, then HAVING, then SELECT, then ORDER BY, and LIMIT at the end.", None),
 ("Once you know this, a lot of error messages start to make sense. For example, it's why WHERE can't use COUNT. The groups don't exist yet when WHERE runs, so you need HAVING.", None),
]),
dict(title="3 beginner mistakes", lines=[
 ("Now three mistakes I see all the time in my students' SQL.", {"type": "big", "text": [("3 beginner", "white"), ("SQL mistakes", "coral")]}),
 ("One. Writing equals NULL. WHERE deck equals NULL returns zero rows, because nothing is ever equal to NULL, not even NULL. You need IS NULL, which finds all 688.", {"type": "table", "cols": ["query", "rows"], "rows": [["WHERE deck = NULL", "0"], ["WHERE deck IS NULL", "688"]], "widths": [700, 260], "hl": [1], "mono": True}),
 ("Two. Integer division. 100 times the survivors divided by the passengers gives 38, because SQLite divides whole numbers as whole numbers. Write 100.0 instead and you get 38.4.", {"type": "table", "cols": ["expression", "result"], "rows": [["100 * SUM(survived) / COUNT(*)", "38"], ["100.0 * SUM(survived) / COUNT(*)", "38.38"]], "widths": [820, 260], "hl": [1], "mono": True}),
 ("That's why every percentage in this video uses 100.0, with the decimal point.", None),
 ("Three. Text needs single quotes, and it must match exactly. In SQLite, sex equals capital F Female finds nobody, because the data says female in lower case.", {"type": "table", "cols": ["query", "rows"], "rows": [["WHERE sex = 'Female'", "0"], ["WHERE sex = 'female'", "314"]], "widths": [700, 260], "hl": [1], "mono": True}),
]),
dict(title="Practice ideas", lines=[
 ("Before we finish, here are three practice questions for you. Try them yourself before you look at any answer.", {"type": "big", "text": [("Your turn", "teal"), ("3 practice questions", "white")]}),
 ("One. What was the average fare in each class?", {"type": "bullets", "items": [("Average fare per class?", "teal")], "step": 0.3}),
 ("Two. How many passengers travelled alone, with no siblings, spouses, parents or children on board?", {"type": "bullets", "items": [("Average fare per class?", "teal"), ("How many travelled alone?", "amber")], "step": 0}),
 ("Three. Which port had the highest share of first class passengers?", {"type": "bullets", "items": [("Average fare per class?", "teal"), ("How many travelled alone?", "amber"), ("Port with most 1st class?", "coral")], "step": 0}),
 ("Hint: the first one is a GROUP BY, the second is a WHERE, and the third needs a JOIN. Post your queries in the comments.", None),
]),
dict(title="Practice answers", lines=[
 ("Here are my answers, so you can check yours.", {"type": "big", "text": [("Practice", "white"), ("answers", "teal")]}),
 ("Average fare per class: about 84 pounds in first class, 21 in second and 14 in third. That's one GROUP BY pclass with AVG of fare.", {"type": "bars", "rows": [("1st class", 84.15, "teal"), ("2nd class", 20.66, "amber"), ("3rd class", 13.68, "coral")], "max": 100, "fmt": "£{:g}"}),
 ("Travelling alone: 537 passengers had no siblings, spouses, parents or children on board. That's WHERE sibsp equals 0 AND parch equals 0, then COUNT.", {"type": "number", "value": "537", "label": "passengers travelling alone", "col": "amber"}),
 ("And first class share by port: Cherbourg wins easily. About half of its passengers were in first class, against 20 percent at Southampton and under 3 percent at Queenstown.", {"type": "bars", "rows": [("Cherbourg", 50.6, "teal"), ("Southampton", 19.7, "amber"), ("Queenstown", 2.6, "coral")], "max": 70, "fmt": "{:g}% 1st class"}),
 ("That also explains query 10. Cherbourg had the best survival rate partly because so many of its passengers were in first class. Always look for the reason behind a number.", None),
]),
dict(title="SQL in a real job", lines=[
 ("In a real analyst job, the tables are much bigger, but the queries are the same.", {"type": "big", "text": [("Same queries,", "white"), ("bigger tables", "teal")]}),
 ("Companies use databases like PostgreSQL, SQL Server, BigQuery or Snowflake. The details change a little between them, but these ten queries work almost everywhere.", {"type": "bullets", "items": [("PostgreSQL", "teal"), ("SQL Server", "amber"), ("BigQuery", "coral"), ("Snowflake", "teal")]}),
 ("If you can write them without looking, you're ready for most SQL questions in a junior data analyst interview.", None),
]),
dict(title="Recap", lines=[
 ("So that's 10 queries: SELECT with LIMIT, WHERE, ORDER BY, COUNT and AVG, missing values, GROUP BY on one and two columns, HAVING, CASE WHEN and JOIN.", {"type": "bullets", "items": [("SELECT, LIMIT, WHERE, ORDER BY", "teal"), ("COUNT, AVG, SUM, missing values", "amber"), ("GROUP BY, HAVING, CASE WHEN", "coral"), ("JOIN", "teal")]}),
 ("With these, you can answer most questions an analyst gets in their first job.", None),
 ("Practise a little every day. Even ten minutes of writing queries makes a big difference.", None),
 ("The free database and all 10 queries are in the description. Try changing each query and see what happens.", None),
 ("Which query should I go deeper on next? Tell me in the comments, and subscribe for more data skills explained simply.", {"type": "end", "text": "AI & data explained simply + code"}),
]),
]
CONTENT = dict(title="SQL for Beginners", say=SAY, scenes=SCENES)
