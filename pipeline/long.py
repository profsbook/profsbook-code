"""Long video, Sun 20 Dec: Machine Learning for Beginners: Train Your First Model in Python (Free Code)."""
SAY = [("AI", "A I"), ("82.1", "eighty two point one"), ("76.7", "seventy six point seven"),  ("ML", "M L"), ("CSV", "C S V"), ("79.4", "seventy nine point four"), ("61.4", "sixty one point four"),
       ("98.5", "ninety eight point five"), ("77.6", "seventy seven point six"), ("84.7", "eighty four point seven"),
       ("max_depth", "max depth"), ("scikit-learn", "sight kit learn"), ("pclass", "P class"), ("sibsp", "sib S P"), ("parch", "parch"),
       ("0.57", "zero point five seven"), ("GitHub", "Git Hub"), ("75.3", "seventy five point three")]

CODE = ["import pandas as pd",
        "from sklearn.model_selection import train_test_split",
        "from sklearn.tree import DecisionTreeClassifier",
        "",
        "df = pd.read_csv(\"titanic.csv\")          # 891 passengers"]
FEAT = ["X = pd.DataFrame({",
        "    \"pclass\": df[\"pclass\"],",
        "    \"female\": (df[\"sex\"] == \"female\").astype(int),",
        "    \"age\":    df[\"age\"].fillna(df[\"age\"].median()),",
        "    \"fare\":   df[\"fare\"],",
        "    \"sibsp\":  df[\"sibsp\"],",
        "    \"parch\":  df[\"parch\"],",
        "})",
        "y = df[\"survived\"]"]
SPLIT = ["X_train, X_test, y_train, y_test = train_test_split(",
         "    X, y, test_size=0.25, random_state=0, stratify=y)",
         "",
         "print(len(X_train), len(X_test))      # 668 223"]
TRAIN = ["model = DecisionTreeClassifier(max_depth=4, random_state=0)",
         "model.fit(X_train, y_train)",
         "",
         "print(model.score(X_train, y_train))  # 0.847",
         "print(model.score(X_test, y_test))    # 0.794"]

SCENES = [
dict(title="Your first model", lines=[
 ("This model predicts who survived the Titanic, and it's right 79.4 percent of the time on passengers it has never seen.", {"type": "number", "value": "79.4%", "label": "test accuracy on passengers the model never saw", "col": "teal"}),
 ("If you just guessed that everyone died, you'd get 61.4 percent. So the model learned something real.", {"type": "bars", "rows": [("Decision tree", 79.4, "teal"), ("Always guess \"died\"", 61.4, "muted")], "max": 100, "fmt": "{:g}%"}),
 ("It's about 50 lines of Python, and it's the first model I'd teach anyone who wants to learn machine learning.", None),
 ("In this video we'll build it step by step: the data, the split, the training, and how to check if the model is any good. The code is free on GitHub.", {"type": "steps", "items": ["Data", "Split", "Train", "Check"]}),
]),
dict(title="What machine learning is", lines=[
 ("First, what is machine learning, in plain words?", {"type": "big", "text": [("What is", "white"), ("machine learning?", "teal")]}),
 ("In normal programming, you write the rules. For example, if a passenger is a woman in first class, predict that she survived.", {"type": "code", "file": "rules.py", "lines": ["if sex == \"female\" and pclass == 1:", "    predict(\"survived\")"]}),
 ("In machine learning, you give the computer examples with the answers, and it works out the rules by itself.", {"type": "steps", "items": ["Examples with answers", "Model learns rules", "Predict new cases"]}),
 ("The examples are called training data. The answer we want to predict is called the target. And the information the model can look at is called the features.", {"type": "table", "cols": ["Word", "Meaning", "In our data"], "rows": [["Features", "what the model sees", "class, sex, age, fare"], ["Target", "what it predicts", "survived, yes or no"], ["Training data", "examples it learns from", "668 passengers"]], "widths": [330, 520, 560]}),
 ("This kind of problem, where the answer is one of a few groups, is called classification. Here there are two groups: survived, or did not.", None),
]),
dict(title="The data", lines=[
 ("We'll use the Titanic passenger data. It's small, it's real, and it's the classic first dataset.", {"type": "code", "file": "first_model.py", "lines": CODE}),
 ("You don't need to install anything. You can run all of this for free in Google Colab, in your browser. Just copy the code from GitHub into a new notebook.", None),
 ("It has 891 passengers. For each one we know the ticket class, sex, age, fare, how many family members were on board, and whether they survived.", None),
 ("If you watched my EDA video, you already know this data has problems. Age is missing for 177 passengers. So we have to deal with that before training.", {"type": "number", "value": "177", "label": "passengers with no age recorded", "col": "amber"}),
]),
dict(title="Features", lines=[
 ("Now we choose the features. A model can only work with numbers, so every column has to become a number.", {"type": "code", "file": "first_model.py", "lines": FEAT}),
 ("Ticket class is already a number: one, two or three.", {"type": "code", "file": "first_model.py", "lines": FEAT, "instant": True, "hl": [1]}),
 ("Sex is text, so I turn it into a column called female: one for women, zero for men.", {"type": "code", "file": "first_model.py", "lines": FEAT, "instant": True, "hl": [2]}),
 ("For the missing ages, I fill in the median age, which is 28. It's simple, and it's good enough for a first model.", {"type": "code", "file": "first_model.py", "lines": FEAT, "instant": True, "hl": [3]}),
 ("Fare, siblings or spouses, and parents or children are already numbers.", {"type": "code", "file": "first_model.py", "lines": FEAT, "instant": True, "hl": [4, 5, 6]}),
 ("And y is the target: the survived column, one or zero.", {"type": "code", "file": "first_model.py", "lines": FEAT, "instant": True, "hl": [8]}),
]),
dict(title="Train and test split", lines=[
 ("This next step is the most important one in the whole video.", {"type": "big", "text": [("The most important", "white"), ("step", "amber")]}),
 ("We split the data. 75 percent goes into a training set that the model learns from. The other 25 percent goes into a test set that we hide until the end.", {"type": "split", "l1": "train: 668", "l2": "test: 223"}),
 ("Why? Because a model can memorise its training data. Testing it on the same data is like giving students the exam questions the night before.", {"type": "big", "text": [("Same data for training and testing", "white"), ("= exam answers in advance", "coral")]}),
 ("The test score tells you how the model does on new passengers. That's the only score that matters.", {"type": "code", "file": "first_model.py", "lines": SPLIT}),
 ("Stratify makes sure both sets have the same share of survivors. And random state makes the split the same every time, so you get my exact numbers.", {"type": "code", "file": "first_model.py", "lines": SPLIT, "instant": True, "hl": [1]}),
]),
dict(title="The baseline", lines=[
 ("Before training anything, I always compute a baseline. What score do you get by just guessing the most common answer?", {"type": "big", "text": [("First, a", "white"), ("baseline", "teal")]}),
 ("Most passengers died, so a lazy model that always says died gets 61.4 percent on the test set.", {"type": "number", "value": "61.4%", "label": "always guessing \"died\"", "col": "muted"}),
 ("That's our bar. If our model can't beat 61.4 percent, it learned nothing useful.", None),
]),
dict(title="Training a decision tree", lines=[
 ("Now the model. I'm using a decision tree, because it's simple, fast, and you can see exactly what it learned. It learns a set of yes or no questions, like a flowchart.", {"type": "tree", "nodes": ["female?", "age 13 or less?", "1st or 2nd class?", "more questions", "more questions", "more questions", "more questions"]}),
 ("It looks at all the training passengers and asks: which question splits them into the cleanest groups of survivors and non survivors?", None),
 ("For our data, the first question it picked was: is the passenger female? That one question already separates a lot of survivors.", None),
 ("Then it keeps asking more questions inside each group. Max depth equals 4 means it can ask at most four questions in a row.", {"type": "code", "file": "first_model.py", "lines": TRAIN, "hl": [0]}),
 ("Training is just one line: model dot fit, with the training data.", {"type": "code", "file": "first_model.py", "lines": TRAIN, "instant": True, "hl": [1]}),
]),
dict(title="How the tree picks a question", lines=[
 ("How does the tree decide which question is best? It tries every feature and many cut points, and measures how mixed each resulting group is.", {"type": "big", "text": [("Which question", "white"), ("splits best?", "teal")]}),
 ("A group where everyone survived, or everyone died, is pure. A group that's half and half is as mixed as it gets.", {"type": "bars", "rows": [("Pure group", 0.0, "teal"), ("Half and half", 0.5, "coral")], "max": 0.6, "fmt": "{:.1f}", "title": "Gini impurity"}),
 ("Scikit-learn measures this with a number called Gini impurity. Zero means pure. The tree picks the question that makes the groups as pure as possible.", None),
 ("Then it repeats the same search inside each new group. That's the whole training algorithm. No magic, just a lot of careful counting.", None),
]),
dict(title="The results", lines=[
 ("So how did it do? On the training data, 84.7 percent. On the test data, 79.4 percent.", {"type": "bars", "rows": [("Train", 84.7, "teal"), ("Test", 79.4, "amber"), ("Baseline", 61.4, "muted")], "max": 100, "fmt": "{:g}%"}),
 ("The test score is a bit lower than the training score. That's normal. The model always does a little better on data it has already seen.", None),
 ("And 79.4 is well above the 61.4 baseline. So the tree really learned a pattern.", None),
]),
dict(title="Where the model is wrong", lines=[
 ("But accuracy hides something. Let's look at where the model goes wrong, with a confusion matrix.", {"type": "matrix", "m": [[133, 4], [42, 44]]}),
 ("Of the 137 passengers in the test set who died, the model got 133 right. Only 4 mistakes.", {"type": "matrix", "m": [[133, 4], [42, 44]], "hl": [[0, 0], [0, 1]]}),
 ("But of the 86 who survived, it found only 44. It said the other 42 had died.", {"type": "matrix", "m": [[133, 4], [42, 44]], "hl": [[1, 0], [1, 1]]}),
 ("So this model is careful about predicting survival. It's good at spotting who died, and much weaker at spotting who survived.", None),
 ("Whether that's acceptable depends on the problem. In medicine, missing a sick patient can be far worse than a false alarm. Always look at the matrix, not just accuracy.", {"type": "big", "text": [("Check the matrix,", "white"), ("not just accuracy", "coral")]}),
]),
dict(title="Deeper is not better", lines=[
 ("Now let's try something. What if we let the tree ask as many questions as it wants?", {"type": "table", "cols": ["max_depth", "Train", "Test"], "rows": [["1", "79.2%", "77.1%"], ["2", "80.1%", "76.7%"], ["3", "84.3%", "78.9%"], ["4", "84.7%", "79.4%"], ["5", "86.4%", "79.4%"], ["8", "90.4%", "75.3%"], ["no limit", "98.5%", "77.6%"]], "widths": [360, 300, 300], "hl": [3], "step": 0.25}),
 ("With no limit, training accuracy jumps to 98.5 percent. But test accuracy drops to 77.6.", {"type": "table", "cols": ["max_depth", "Train", "Test"], "rows": [["1", "79.2%", "77.1%"], ["2", "80.1%", "76.7%"], ["3", "84.3%", "78.9%"], ["4", "84.7%", "79.4%"], ["5", "86.4%", "79.4%"], ["8", "90.4%", "75.3%"], ["no limit", "98.5%", "77.6%"]], "widths": [360, 300, 300], "hl": [6], "step": 0}),
 ("This is called overfitting. The big tree memorised the training passengers, including random noise, so it does worse on new ones.", {"type": "big", "text": [("Overfitting:", "coral"), ("memorising instead of learning", "white")]}),
 ("Depth 4 and 5 give the best test score here. A simpler model often generalises better.", None),
]),
dict(title="Other models", lines=[
 ("A decision tree is a great first model, but it's not the only one. I added two more at the end of the code file, on exactly the same split.", {"type": "bars", "rows": [("Random forest", 82.1, "teal"), ("Decision tree", 79.4, "amber"), ("Logistic regression", 76.7, "coral"), ("Baseline", 61.4, "muted")], "max": 100, "fmt": "{:g}%", "bh": 54, "gap": 34}),
 ("A random forest trains 200 trees, each on a slightly different sample of the data, and lets them vote. It scored 82.1 percent, the best of the three.", None),
 ("Logistic regression, a simple straight line model, scored 76.7. Still far above the baseline, and very easy to explain.", None),
 ("This is how real projects work. Start simple, set a baseline, then try a few models on the same test set and compare them fairly.", None),
]),
dict(title="What the model used", lines=[
 ("A nice thing about decision trees is that you can see what they used. Scikit-learn gives each feature an importance score.", {"type": "bars", "rows": [("female", 0.572, "teal"), ("pclass", 0.142, "amber"), ("fare", 0.123, "amber"), ("age", 0.086, "muted"), ("sibsp", 0.065, "muted"), ("parch", 0.011, "muted")], "max": 0.6, "fmt": "{:.2f}", "step": 0.3, "bh": 46, "gap": 28}),
 ("Sex is by far the most important, at 0.57. Then ticket class and fare. This matches what we found in the data: women and first class passengers survived much more often.", None),
 ("This is a good habit. If a model relies on a feature that makes no sense, something is wrong with your data.", None),
]),
dict(title="Predicting new passengers", lines=[
 ("Finally, let's use the model. I made up two new passengers, both aged 30.", {"type": "table", "cols": ["Passenger", "Prediction"], "rows": [["Woman, 1st class, fare 80", "survived (100%)"], ["Man, 3rd class, fare 8", "died (10% survive)"]], "widths": [620, 520]}),
 ("For the woman in first class, the tree says 100 percent survival. For the man in third class, 10 percent.", None),
 ("A word of caution about that 100 percent. It only means every similar passenger in the training data survived. Real life is never that certain, so treat these numbers as rough.", {"type": "big", "text": [("100% means", "white"), ("\"every similar case\"", "amber"), ("not \"certain\"", "coral")]}),
]),
dict(title="Beginner mistakes", lines=[
 ("Before we finish, here are four mistakes I see a lot in student projects.", {"type": "big", "text": [("4 beginner", "white"), ("mistakes", "coral")]}),
 ("One. Testing on the training data. You'll get a great number that means nothing.", {"type": "bullets", "items": [("Testing on training data", "coral")], "step": 0.3}),
 ("Two. No baseline. Without it, you can't tell if 79 percent is good or bad.", {"type": "bullets", "items": [("Testing on training data", "coral"), ("No baseline", "coral")], "step": 0}),
 ("Three. Leaking the answer. If a feature is only known after the event, like whether a passenger was in a lifeboat, the model cheats.", {"type": "bullets", "items": [("Testing on training data", "coral"), ("No baseline", "coral"), ("Features that leak the answer", "coral")], "step": 0}),
 ("Four. Looking only at accuracy. As we saw, the confusion matrix can tell a very different story.", {"type": "bullets", "items": [("Testing on training data", "coral"), ("No baseline", "coral"), ("Features that leak the answer", "coral"), ("Only looking at accuracy", "coral")], "step": 0}),
]),
dict(title="Recap", lines=[
 ("So here's the whole workflow, and you'll use it for almost every machine learning project.", {"type": "steps", "items": ["Pick features", "Split train and test", "Baseline", "Train", "Check on test"], "size": 34}),
 ("Turn your columns into numbers. Split the data, and hide the test set. Compute a baseline. Train the model. Then check the test score and the confusion matrix.", None),
 ("If you're new, don't try to memorise the code. Focus on the workflow, because it stays the same when the data and the model change.", None),
 ("Try changing max depth, or adding a new feature, and see if you can beat 79.4 percent. Post your score in the comments.", {"type": "big", "text": [("Can you beat", "white"), ("79.4%?", "teal")], "pill": "post your score in the comments"}),
 ("The code is free on GitHub, link in the description. Subscribe for more AI and data explained simply.", {"type": "end", "text": "AI & data explained simply + code"}),
]),
]

CONTENT = dict(title="Machine Learning for Beginners", say=SAY, scenes=SCENES)
