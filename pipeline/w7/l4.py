"""L4, Sun 27 Dec: SQL Interview Questions for Data Analysts: 10 Questions With Answers (Free Practice Database)."""
SAY = [("SQL", "sequel"), ("GROUP BY", "group by"), ("ORDER BY", "order by"), ("ROW_NUMBER", "row number"), ("DENSE_RANK", "dense rank"),
       ("100.0", "one hundred point zero"), ("47.3", "forty seven point three"), ("24.2", "twenty four point two"), ("8.05", "eight point zero five"),
       ("CTE", "C T E"), ("IDs", "I Ds"), ("COALESCE", "coalesce"), ("NULL", "null")]
F = "interview.sql"
def code(*lines, hl=None): return {"type": "code", "file": F, "lines": list(lines), "hl": hl or [], "size": 32}
def tab(cols, rows, widths=None, hl=None, step=0.2, mono=False): return {"type": "table", "cols": cols, "rows": rows, "widths": widths, "hl": hl or [], "step": step, "mono": mono}

SCENES = [
dict(title="The trap", lines=[
 ("Here's a SQL question that catches a lot of people in interviews. Find the second highest fare on the Titanic.", {"type": "big", "text": [("Find the second", "white"), ("highest fare", "teal")]}),
 ("Most people write ORDER BY fare descending, LIMIT 1, OFFSET 1. And they get 512 pounds 33. That's wrong. It's the highest fare again.", tab(["query", "result"], [["ORDER BY fare DESC LIMIT 1 OFFSET 1", "512.33  wrong"]], [900, 320], [], mono=True)),
 ("Three passengers paid exactly that amount, so skipping one row isn't enough. The right answer is 263 pounds.", tab(["query", "result"], [["ORDER BY fare DESC LIMIT 1 OFFSET 1", "512.33  wrong"], ["MAX(fare) below the maximum", "263  right"]], [900, 320], [1], step=0, mono=True)),
 ("In this video, I'll go through 10 SQL questions that data analyst interviews ask again and again. For each one, I'll show the query, the real result, and the trap to avoid.", {"type": "steps", "items": ["Question", "Query", "Real result", "The trap"]}),
 ("You can run every query yourself on the free practice database. The link is in the description.", {"type": "big", "text": [("10 interview questions", "white"), ("free practice database", "teal")]}),
]),
dict(title="Q1. COUNT", lines=[
 ("Question one. What's the difference between COUNT star and COUNT of a column?", {"type": "big", "text": [("Q1", "teal"), ("COUNT(*) vs COUNT(column)", "white")]}),
 ("COUNT star counts rows. COUNT of a column counts only the rows where that column isn't empty.", code("SELECT COUNT(*),", "       COUNT(age),", "       COUNT(deck)", "FROM passengers;")),
 ("On our passengers table, COUNT star gives 891. COUNT of age gives 714, because 177 ages are missing. And COUNT of deck gives just 203.", {"type": "bars", "rows": [("COUNT(*)", 891, "teal"), ("COUNT(age)", 714, "amber"), ("COUNT(deck)", 203, "coral")], "max": 891, "fmt": "{:g}"}),
 ("So if an interviewer asks how many passengers have an age recorded, COUNT star is the wrong answer. That one difference is behind a lot of wrong numbers in real reports.", None),
]),
dict(title="Q2. WHERE vs HAVING", lines=[
 ("Question two. WHERE or HAVING?", {"type": "big", "text": [("Q2", "teal"), ("WHERE vs HAVING", "white")]}),
 ("WHERE filters rows before they're grouped. HAVING filters groups after they're made. Say the question is: which ports had more than 100 passengers board?", tab(["", "WHERE", "HAVING"], [["filters", "rows", "groups"], ["runs", "before GROUP BY", "after GROUP BY"]], [220, 420, 420])),
 ("You can't write WHERE COUNT star greater than 100, because the count doesn't exist yet when WHERE runs. You group by port first, then use HAVING.", code("SELECT embarked, COUNT(*)", "FROM passengers", "GROUP BY embarked", "HAVING COUNT(*) > 100;", hl=[3])),
 ("The result is Southampton with 644 and Cherbourg with 168. Queenstown had 77, so it drops out.", {"type": "bars", "rows": [("Southampton", 644, "teal"), ("Cherbourg", 168, "teal"), ("Queenstown", 77, "muted")], "max": 644, "fmt": "{:g}", "title": "passengers per port (line at 100)"}),
 ("A simple way to remember it: WHERE is for rows, HAVING is for groups.", {"type": "big", "text": [("WHERE: rows", "teal"), ("HAVING: groups", "amber")]}),
]),
dict(title="Q3. Second highest", lines=[
 ("Question three is the one from the start. Find the second highest fare.", {"type": "big", "text": [("Q3", "teal"), ("The second highest value", "white")]}),
 ("The safe way is to ask for the biggest fare that's smaller than the maximum. SELECT MAX fare FROM passengers WHERE fare is less than a subquery that finds the maximum fare. That gives 263 pounds, which is correct.", code("SELECT MAX(fare)", "FROM passengers", "WHERE fare < (SELECT MAX(fare)", "              FROM passengers);", "-- 263.0", hl=[2, 4])),
 ("The OFFSET version failed because of ties: three passengers paid the top fare of 512 pounds 33. Another correct option is SELECT DISTINCT fare, ORDER BY fare descending, LIMIT 1, OFFSET 1. DISTINCT removes the duplicates first.", code("SELECT DISTINCT fare", "FROM passengers", "ORDER BY fare DESC", "LIMIT 1 OFFSET 1;", "-- 263.0", hl=[0, 4])),
 ("Whenever you see \"second highest\" in an interview, think about ties straight away.", {"type": "big", "text": [("\"Second highest\"?", "white"), ("Think about ties", "coral")]}),
]),
dict(title="Q4. Duplicates", lines=[
 ("Question four. Find the duplicates. This one comes up all the time, because real data is full of them.", {"type": "big", "text": [("Q4", "teal"), ("Find the duplicates", "white")]}),
 ("The pattern is GROUP BY the column, then HAVING COUNT star greater than 1.", code("SELECT fare, COUNT(*)", "FROM passengers", "GROUP BY fare", "HAVING COUNT(*) > 1", "ORDER BY COUNT(*) DESC;", hl=[2, 3])),
 ("On the fare column, 151 different fare values were paid by more than one passenger. The most common was 8.05 pounds, paid by 43 people.", tab(["fare", "passengers"], [["8.05", "43"], ["13.00", "42"], ["7.90", "38"]], [400, 400], [0])),
 ("In a real job you'd run the same query on customer emails or order IDs, to catch records that were loaded twice.", {"type": "bullets", "items": [("customer emails", "teal"), ("order IDs", "amber"), ("rows loaded twice", "coral")]}),
]),
dict(title="Q5. JOINs", lines=[
 ("Question five. What's the difference between an INNER JOIN and a LEFT JOIN?", {"type": "big", "text": [("Q5", "teal"), ("INNER JOIN vs LEFT JOIN", "white")]}),
 ("Our database has a second table called ports, with the full name of each port. If I INNER JOIN passengers to ports, I get 889 rows. With a LEFT JOIN, I get 891.", tab(["join", "rows"], [["passengers INNER JOIN ports", "889"], ["passengers LEFT JOIN ports", "891"]], [800, 260], [1], mono=True)),
 ("Two passengers are missing from the inner join, because their port is empty, so there's nothing to match. An INNER JOIN keeps only rows that match on both sides. A LEFT JOIN keeps every row from the left table and fills the gaps with NULL.", tab(["", "INNER JOIN", "LEFT JOIN"], [["keeps", "only matches", "every left row"], ["rows", "889", "891"]], [220, 420, 420], [1])),
 ("If your row count drops after a join, this is usually why.", {"type": "big", "text": [("Rows disappeared?", "white"), ("Check your JOIN", "coral")]}),
]),
dict(title="Q6. Percentages", lines=[
 ("Question six. Show the survival rate for each class, as a percentage.", {"type": "big", "text": [("Q6", "teal"), ("Percentage per group", "white")]}),
 ("Group by class, then take 100.0 times the sum of survived, divided by the count. First class: 63 percent. Second class: 47.3. Third class: 24.2.", {"type": "bars", "rows": [("1st class", 63.0, "teal"), ("2nd class", 47.3, "amber"), ("3rd class", 24.2, "coral")], "max": 100, "fmt": "{:g}%", "title": "survival rate"}),
 ("Notice I wrote 100.0, not 100. In many databases, a whole number divided by a whole number gives a whole number, and your percentages come out rounded or as zero.", code("SELECT pclass,", "  100.0 * SUM(survived) / COUNT(*)", "FROM passengers", "GROUP BY pclass;", hl=[1])),
 ("Interviewers love checking whether you know that. And summing a column of ones and zeros is a handy trick: it counts the ones.", None),
]),
dict(title="Q7. Top 1 per group", lines=[
 ("Question seven. Find the most expensive ticket in each class. This is the classic top-N-per-group question, and the cleanest answer is a window function.", {"type": "big", "text": [("Q7", "teal"), ("Top 1 in each group", "white")]}),
 ("ROW_NUMBER, OVER, PARTITION BY class, ORDER BY fare descending. That numbers the passengers inside each class, from the highest fare down. Then you keep the rows where the number is 1.", code("SELECT * FROM (", "  SELECT pclass, fare,", "    ROW_NUMBER() OVER (", "      PARTITION BY pclass", "      ORDER BY fare DESC) AS rn", "  FROM passengers)", "WHERE rn = 1;", hl=[2, 3, 4, 6])),
 ("First class: 512 pounds 33. Second class: 73 pounds 50. Third class: 69 pounds 55.", tab(["class", "top fare"], [["1", "512.33"], ["2", "73.50"], ["3", "69.55"]], [300, 400])),
 ("One warning. In first class, three people share the top fare, and ROW_NUMBER picks only one of them. If the question says \"all passengers with the top fare\", use RANK instead. That leads to the next question.", {"type": "big", "text": [("Ties?", "coral"), ("ROW_NUMBER keeps only one", "white")]}),
]),
dict(title="Q8. Ranking", lines=[
 ("Question eight. ROW_NUMBER, RANK or DENSE_RANK?", {"type": "big", "text": [("Q8", "teal"), ("ROW_NUMBER, RANK, DENSE_RANK", "white")]}),
 ("Look at the top fares. Three passengers paid 512 pounds 33, then three paid 263. ROW_NUMBER gives 1, 2, 3, 4. Every row gets its own number.", tab(["fare", "ROW_NUMBER", "RANK", "DENSE_RANK"], [["512.33", "1", "1", "1"], ["512.33", "2", "1", "1"], ["512.33", "3", "1", "1"], ["263.00", "4", "4", "2"], ["263.00", "5", "4", "2"], ["263.00", "6", "4", "2"]], [300, 330, 230, 330], [3])),
 ("RANK gives 1, 1, 1, then 4. Ties share a rank, and the next numbers are skipped. DENSE_RANK gives 1, 1, 1, then 2. Ties share a rank, and nothing is skipped.", None),
 ("So DENSE_RANK equals 2 is another neat answer to question three, and it works for the third or fourth highest too.", {"type": "big", "text": [("DENSE_RANK = 2", "teal"), ("the second highest, ties handled", "white")]}),
]),
dict(title="Q9. Above group average", lines=[
 ("Question nine. Find passengers who paid more than the average for their own class.", {"type": "big", "text": [("Q9", "teal"), ("Above the group average", "white")]}),
 ("You can't compare everyone with one overall average, because first-class tickets would win every time. You need each class's own average. A correlated subquery does it: for every passenger, it works out the average fare of their class and compares.", code("SELECT COUNT(*)", "FROM passengers p", "WHERE fare > (", "  SELECT AVG(fare) FROM passengers q", "  WHERE q.pclass = p.pclass);", "-- 298", hl=[3, 4])),
 ("The averages are 84 pounds 15 in first class, 20 pounds 66 in second and 13 pounds 68 in third. 298 passengers paid more than their class average, including 152 of the 491 in third class.", tab(["class", "average fare", "paid more"], [["1", "84.15", "66 of 216"], ["2", "20.66", "80 of 184"], ["3", "13.68", "152 of 491"]], [240, 400, 400], [2])),
 ("You can write the same thing with a CTE, which many interviewers find easier to read.", None),
]),
dict(title="Q10. Missing values", lines=[
 ("Question ten. How do you handle missing values?", {"type": "big", "text": [("Q10", "teal"), ("Missing values", "white")]}),
 ("First, never write equals NULL. It returns nothing, even when there are hundreds of empty rows. Use IS NULL. For the deck column, that finds 688 rows.", tab(["query", "rows"], [["WHERE deck = NULL", "0"], ["WHERE deck IS NULL", "688"]], [700, 260], [1], mono=True)),
 ("Second, when you want missing values to show up in a report, use COALESCE. COALESCE of deck and the word Unknown turns every empty deck into Unknown. Group by that, and Unknown is the biggest group by far.", {"type": "bars", "rows": [("Unknown", 688, "coral"), ("Deck C", 59, "teal"), ("Deck B", 47, "teal")], "max": 688, "fmt": "{:g}", "title": "COALESCE(deck, 'Unknown')"}),
 ("That tells your manager something important: most of the deck data is missing, so don't draw big conclusions from it.", None),
]),
dict(title="Recap", lines=[
 ("Let's recap the ten. COUNT star versus COUNT of a column. WHERE versus HAVING. The second highest value, with ties. Finding duplicates. INNER versus LEFT JOIN.", {"type": "bullets", "items": [("COUNT(*) vs COUNT(col)", "teal"), ("WHERE vs HAVING", "teal"), ("Second highest, ties", "teal"), ("Duplicates", "teal"), ("INNER vs LEFT JOIN", "teal")], "step": 1.2}),
 ("Percentages with 100.0. Top one per group. ROW_NUMBER, RANK and DENSE_RANK. Above the group average. And missing values with IS NULL and COALESCE.", {"type": "bullets", "items": [("Percentages: 100.0", "amber"), ("Top 1 per group", "amber"), ("RANK vs DENSE_RANK", "amber"), ("Above group average", "amber"), ("IS NULL, COALESCE", "amber")], "step": 1.2}),
 ("Here's how to practise. Pause this video, open the free database, and try each question before you look at my answer. The full queries and results are in the description.", {"type": "steps", "items": ["Pause", "Open the database", "Try it", "Check my answer"]}),
 ("If you're preparing for a data analyst job, watch my 10 SQL queries video next. It covers the basics these questions build on. And tell me in the comments which interview question you'd like me to answer next.", {"type": "end", "text": "Get your first data job + free practice files"}),
]),
]
CONTENT = dict(title="SQL Interview Questions", say=SAY, scenes=SCENES)
