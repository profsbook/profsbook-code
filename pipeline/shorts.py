"""Shorts for Thu 17 to Sun 20 Dec (AI voice)."""
SAY = [("AI", "A I"), ("ML", "M L"), ("RAG", "rag"), ("79.4", "seventy nine point four")]
END = {"type": "end", "text": "AI & data explained simply", "cta": "FOLLOW"}

SHORTS = [
dict(id="what-is-ml", label="TECH IN 60 SECONDS", cover=["What is", "machine learning?"], say=SAY, scenes=[dict(lines=[
 ("What is machine learning?", {"type": "big", "text": [("What is", "white"), ("machine learning?", "teal")]}),
 ("In normal programming, you write the rules.", {"type": "big", "text": [("You write", "white"), ("the rules", "amber")], "pill": "normal programming"}),
 ("If an email says free money, mark it as spam.", {"type": "code", "lines": ["if \"free money\" in email:", "    mark_as_spam(email)"], "instant": False, "file": "rules.py"}),
 ("Machine learning flips that.", {"type": "big", "text": [("Machine learning", "teal"), ("flips it", "white")]}),
 ("You give the computer thousands of examples, emails marked spam or not spam,", {"type": "bullets", "items": [("spam: \"You won $1,000,000\"", "coral"), ("not spam: \"Lecture moved to 2 pm\"", "teal"), ("spam: \"Claim your free gift\"", "coral"), ("not spam: \"Your marks are out\"", "teal")], "step": 0.4, "size": 44}),
 ("and it works out the rules by itself.", {"type": "steps", "items": ["Examples", "Model learns", "Rules"]}),
 ("Then it uses those rules on emails it has never seen.", None),
 ("That's it. Learning rules from examples.", {"type": "big", "text": [("Learning rules", "white"), ("from examples", "teal")]}),
 ("The full beginner video is on my channel.", END),
])]),
dict(id="confusion-matrix", label="TECH IN 60 SECONDS", cover=["79% accurate", "but look closer"], say=SAY, scenes=[dict(lines=[
 ("My model is 79 percent accurate. Sounds good, right?", {"type": "number", "value": "79.4%", "label": "test accuracy, Titanic decision tree", "col": "teal"}),
 ("Look closer. In the test set, 86 passengers survived.", {"type": "number", "value": "86", "label": "passengers who really survived", "col": "amber"}),
 ("My model correctly found only 44 of them. It said the other 42 had died.", {"type": "matrix", "m": [[133, 4], [42, 44]], "hl": [[1, 0], [1, 1]]}),
 ("This table is called a confusion matrix, and it shows exactly where a model goes wrong.", None),
 ("So always check it, not just accuracy.", {"type": "big", "text": [("Check the matrix,", "white"), ("not just accuracy", "coral")]}),
 ("Free code on my channel.", END),
])]),
dict(id="what-is-embedding", label="TECH IN 60 SECONDS", cover=["How AI knows", "what you mean"], say=SAY, scenes=[dict(lines=[
 ("How does AI know that cat and dog are related?", {"type": "big", "text": [("How does AI know", "white"), ("cat is like dog?", "teal")]}),
 ("It turns every word into a list of numbers called an embedding.", {"type": "code", "lines": ["\"cat\" -> [0.21, -0.48, 0.77, ...]", "\"dog\" -> [0.19, -0.44, 0.71, ...]", "\"car\" -> [-0.63, 0.12, 0.05, ...]", "# example numbers"], "file": "embeddings"}),
 ("Words with similar meanings get similar numbers, so they sit close together on a map.", {"type": "bullets", "items": [("cat and dog: close", "teal"), ("lion and tiger: close", "teal"), ("cat and car: far apart", "coral")]}),
 ("This is how AI search finds what you mean, even when you use different words.", {"type": "big", "text": [("Search by meaning,", "white"), ("not exact words", "amber")]}),
 ("It's also the engine behind RAG. Follow for more.", END),
])]),
dict(id="first-ml-model", label="TECH IN 60 SECONDS", cover=["Your first ML model", "in 7 lines"], say=SAY, scenes=[dict(lines=[
 ("You can train your first machine learning model in about seven lines of Python.", {"type": "big", "text": [("Your first ML model", "white"), ("in 7 lines", "teal")]}),
 ("Load the Titanic data. Pick the columns the model can see.", {"type": "code", "file": "first_model.py", "size": 25, "lines": ["df = pd.read_csv(\"titanic.csv\")", "df[\"female\"] = df[\"sex\"] == \"female\"", "X = df[[\"pclass\", \"female\", \"age\",", "        \"fare\", \"sibsp\", \"parch\"]].fillna(28)", "y = df[\"survived\"]", "a, b, c, d = train_test_split(X, y, stratify=y,", "                              random_state=0)", "m = DecisionTreeClassifier(max_depth=4)", "m.fit(a, c).score(b, d)   # 0.794"], "hl": [0, 1, 2, 3, 4], "cps": 70}),
 ("Split it. Three quarters to learn from, a quarter to test.", {"type": "split", "l1": "75% learn", "l2": "25% test"}),
 ("Train a decision tree, and check the score.", {"type": "code", "file": "first_model.py", "size": 25, "instant": True, "lines": ["df = pd.read_csv(\"titanic.csv\")", "df[\"female\"] = df[\"sex\"] == \"female\"", "X = df[[\"pclass\", \"female\", \"age\",", "        \"fare\", \"sibsp\", \"parch\"]].fillna(28)", "y = df[\"survived\"]", "a, b, c, d = train_test_split(X, y, stratify=y,", "                              random_state=0)", "m = DecisionTreeClassifier(max_depth=4)", "m.fit(a, c).score(b, d)   # 0.794"], "hl": [7, 8]}),
 ("Mine got 79.4 percent on passengers it had never seen. Guessing alone gets about 61.", {"type": "bars", "rows": [("Decision tree", 79.4, "teal"), ("Always guess", 61.4, "muted")], "max": 100, "fmt": "{:g}%"}),
 ("The full step by step video is on my channel tonight.", END),
])]),
]
