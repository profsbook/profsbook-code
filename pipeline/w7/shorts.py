"""Shorts for Mon 21 to Sun 27 Dec (AI voice). Scripts from the recording pack doc."""
SAY = [("AI", "A I"), ("ChatGPT", "Chat G P T"), ("SQL", "sequel"), ("RAG", "rag"), ("GROUP BY", "group by"),
       ("98.5", "ninety eight point five"), ("77.6", "seventy seven point six"), ("84.7", "eighty four point seven"),
       ("79.4", "seventy nine point four"), ("96.8", "ninety six point eight"), ("13.5", "thirteen point five"),
       ("42.7", "forty two point seven"), ("7.1", "seven point one"), ("14.45", "fourteen pounds forty five")]
END = {"type": "end", "text": "AI & data explained simply", "cta": "FOLLOW"}

SHORTS = [
dict(id="what-is-a-token", cover=["ChatGPT never", "read your words"], say=SAY, scenes=[dict(lines=[
 ("ChatGPT has never read a single word you typed.", {"type": "big", "text": [("ChatGPT never read", "white"), ("your words", "teal")]}),
 ("It reads tokens.", {"type": "big", "text": [("It reads", "white"), ("tokens", "amber")]}),
 ("A token is a small piece of text, about four characters in English, or three quarters of a word.", {"type": "bullets", "items": [("1 token = about 4 characters", "teal"), ("= about 3/4 of a word", "teal"), ("100 tokens = about 75 words", "amber")]}),
 ("Your message is cut into tokens, each token becomes a number, and the model only ever sees the numbers.", {"type": "steps", "items": ["Your text", "Tokens", "Numbers", "Model"]}),
 ("That's why AI limits are counted in tokens, and why it can struggle to count the letters in a word.", {"type": "big", "text": [("Limits in tokens,", "white"), ("letters it never saw", "coral")]}),
 ("Full explanation on my channel.", END),
])]),
dict(id="why-ai-makes-things-up", cover=["Why AI lies", "with confidence"], say=SAY, scenes=[dict(lines=[
 ("Why does ChatGPT make things up?", {"type": "big", "text": [("Why does ChatGPT", "white"), ("make things up?", "coral")]}),
 ("Because it was trained to predict the next word, not to check facts.", {"type": "bars", "rows": [("mat", 40, "teal"), ("floor", 20, "amber"), ("sofa", 10, "muted")], "max": 50, "fmt": "{:g}%", "title": "\"The cat sat on the ...\" (example)"}),
 ("It picks the words that sound most likely, and a sentence can sound likely and still be false.", {"type": "big", "text": [("Sounds likely", "white"), ("is not the same as true", "coral")]}),
 ("So when it never saw the right fact, it still writes something that sounds right.", None),
 ("My rule as a lecturer: ask for sources, then open them. AI can invent paper titles that look completely real.", {"type": "steps", "items": ["Ask for sources", "Open every source", "Check the numbers"]}),
 ("Follow for more.", END),
])]),
dict(id="mean-vs-median", cover=["The average", "lies"], say=SAY, scenes=[dict(lines=[
 ("The average Titanic ticket cost 32 pounds.", {"type": "number", "value": "£32.20", "label": "average (mean) fare, 891 passengers", "col": "amber"}),
 ("But half the passengers paid 14.45 or less. That's the median, the middle value.", {"type": "bars", "rows": [("Mean", 32.2, "amber"), ("Median", 14.45, "teal")], "max": 40, "fmt": "£{:g}"}),
 ("Why the big gap? A few tickets cost over 500 pounds, and they pull the average up.", {"type": "number", "value": "£512", "label": "the highest fare, paid by 3 passengers", "col": "coral"}),
 ("The median ignores those extremes.", None),
 ("So for salaries, house prices, or anything with a few huge values, look at the median first.", {"type": "big", "text": [("Skewed data?", "white"), ("Use the median", "teal")]}),
 ("Follow for more.", END),
])]),
dict(id="sql-group-by", cover=["Learn this", "SQL query first"], say=SAY, scenes=[dict(lines=[
 ("If you learn one SQL query, learn GROUP BY.", {"type": "big", "text": [("Learn this", "white"), ("SQL query first", "teal")]}),
 ("It splits your rows into groups and gives you a summary for each one.", {"type": "code", "file": "queries.sql", "size": 27, "lines": ["SELECT pclass, sex,", "  ROUND(100.0 * AVG(survived), 1) AS pct", "FROM passengers", "GROUP BY pclass, sex;"], "hl": [3]}),
 ("On the Titanic data, one query grouped by class and sex shows that 96.8 percent of women in first class survived,", {"type": "table", "cols": ["class", "sex", "survived"], "rows": [["1", "female", "96.8%"], ["1", "male", "36.9%"], ["2", "female", "92.1%"], ["2", "male", "15.7%"], ["3", "female", "50.0%"], ["3", "male", "13.5%"]], "widths": [200, 300, 300], "hl": [0], "step": 0.15}),
 ("but only 13.5 percent of men in third class.", {"type": "table", "cols": ["class", "sex", "survived"], "rows": [["1", "female", "96.8%"], ["1", "male", "36.9%"], ["2", "female", "92.1%"], ["2", "male", "15.7%"], ["3", "female", "50.0%"], ["3", "male", "13.5%"]], "widths": [200, 300, 300], "hl": [0, 5], "step": 0}),
 ("The free practice database and the full SQL video are on my channel.", END),
])]),
dict(id="never-test-on-training-data", cover=["98.5% accurate...", "or not?"], say=SAY, scenes=[dict(lines=[
 ("Never test your model on the data it learned from.", {"type": "big", "text": [("Never test on", "white"), ("training data", "coral")]}),
 ("I trained a decision tree on Titanic passengers. On its own training data, it was 98.5 percent accurate.", {"type": "number", "value": "98.5%", "label": "accuracy on its own training data", "col": "teal"}),
 ("On passengers it had never seen, only 77.6 percent.", {"type": "bars", "rows": [("Training data", 98.5, "teal"), ("New passengers", 77.6, "coral")], "max": 100, "fmt": "{:g}%"}),
 ("The first number is memory. The second one is skill.", {"type": "big", "text": [("Train score = memory", "white"), ("Test score = skill", "teal")]}),
 ("Always keep a test set aside, and only report the test score.", {"type": "split", "l1": "train 75%", "l2": "test 25%"}),
 ("Follow for more.", END),
])]),
dict(id="overfitting", cover=["Simpler model,", "better result"], say=SAY, scenes=[dict(lines=[
 ("This is overfitting.", {"type": "big", "text": [("This is", "white"), ("overfitting", "coral")]}),
 ("Same Titanic decision tree, but now I limit it to four levels of questions.", {"type": "code", "file": "overfit_demo.py", "size": 27, "lines": ["DecisionTreeClassifier(max_depth=None)", "DecisionTreeClassifier(max_depth=4)"], "hl": [1]}),
 ("Training accuracy drops, from 98.5 to 84.7 percent.", {"type": "table", "cols": ["tree", "train", "test"], "rows": [["no limit", "98.5%", "77.6%"], ["4 levels", "84.7%", "79.4%"]], "widths": [300, 260, 260], "hl": [], "step": 0.3}),
 ("But on new passengers, it goes up, from 77.6 to 79.4.", {"type": "table", "cols": ["tree", "train", "test"], "rows": [["no limit", "98.5%", "77.6%"], ["4 levels", "84.7%", "79.4%"]], "widths": [300, 260, 260], "hl": [1], "step": 0}),
 ("The unlimited tree memorised the training passengers, noise and all. The simpler one learned the real pattern.", {"type": "big", "text": [("Memorising", "coral"), ("vs learning", "teal")]}),
 ("Doing better on new data is what counts.", END),
])]),
dict(id="rag-in-30-seconds", cover=["Make AI read", "YOUR documents"], say=SAY, scenes=[dict(lines=[
 ("A language model only knows what it saw in training, so it guesses about your documents.", {"type": "big", "text": [("AI guesses about", "white"), ("your documents", "coral")]}),
 ("RAG fixes that in three steps.", {"type": "big", "text": [("RAG", "teal"), ("fixes it in 3 steps", "white")]}),
 ("Find the parts of your documents that match the question. Give them to the model.", {"type": "steps", "items": ["Find matching chunks", "Give them to the model", "Answer only from them"]}),
 ("Tell it to answer only from them, and to say I don't know if the answer isn't there.", None),
 ("In the original 2020 paper, people found RAG more factual in 42.7 percent of cases, and the model without it in 7.1.", {"type": "bars", "rows": [("With RAG", 42.7, "teal"), ("Without", 7.1, "coral")], "max": 50, "fmt": "{:g}%", "title": "More factual (Lewis et al., 2020)"}),
 ("Free code on my channel.", END),
])]),
]
