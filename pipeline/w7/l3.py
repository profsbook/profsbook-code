"""L3, Sun 27 Dec: RAG Explained: Make AI Answer From Your Own Documents (Free Python Code)."""
SAY = [("RAG", "rag"), ("AI", "A I"), ("BART", "Bart"), ("DPR", "D P R"), ("TF-IDF", "T F I D F"), ("NeurIPS", "Neur I P S"),
       ("42.7", "forty two point seven"), ("7.1", "seven point one"), ("44.5", "forty four point five"), ("34.5", "thirty four point five"),
       ("45.2", "forty five point two"), ("37.4", "thirty seven point four"), ("0.978", "zero point nine seven eight"), ("rag.py", "rag dot py"),
       ("GitHub", "Git Hub"), ("T5", "T five"), ("CNN", "C N N"), ("EDA", "E D A"), ("README", "read me"), ("readme", "read me"), ("API", "A P I"), ("3.16", "three point one six"), ("1.62", "one point six two")]
TERM = lambda *lines: {"type": "code", "file": "terminal", "lines": list(lines), "instant": True, "size": 30}
SCENES = [
dict(title="Look it up first", lines=[
 ("Ask a language model a question it doesn't know, and it will often make up an answer.", {"type": "big", "text": [("AI makes things up", "white"), ("when it doesn't know", "coral")]}),
 ("In 2020, researchers at Facebook AI tested a simple fix: let the model look things up before it answers.", {"type": "big", "text": [("The fix:", "white"), ("look it up first", "teal")]}),
 ("When people compared the answers, they found the new model more factual in 42.7 percent of cases. The old model won in only 7.1 percent.", {"type": "bars", "rows": [("With retrieval (RAG)", 42.7, "teal"), ("Without (BART)", 7.1, "coral")], "max": 50, "fmt": "{:g}%", "title": "Which answer was more factual? (human judges)"}),
 ("That fix is called RAG, and today almost every company chatbot that answers from its own documents uses it.", {"type": "big", "text": [("RAG", "teal"), ("Retrieval-Augmented Generation", "white")]}),
 ("In this video, I'll explain how it works, and then we'll build one in plain Python, with no frameworks. The code is free.", {"type": "steps", "items": ["The problem", "The paper", "The code", "Run it"]}),
]),
dict(title="The problem", lines=[
 ("A language model learns by predicting the next word. Everything it knows is stored in its parameters, the numbers it learned during training.", {"type": "big", "text": [("Everything it knows", "white"), ("is in its parameters", "amber")]}),
 ("That causes three problems.", {"type": "bullets", "items": [("It can't know what happened after training", "coral"), ("It can't see your private documents", "coral"), ("When it doesn't know, it guesses", "coral")], "step": 1.5}),
 ("First, it can't know anything that happened after training. Second, it can't know your private documents, like your lecture notes or your company's policies. Third, when it doesn't know, it often guesses with confidence.", None),
 ("You could retrain the model on new data, but that's slow and expensive. RAG takes a different route. Leave the model as it is, and hand it the right information at the moment it answers.", {"type": "table", "cols": ["", "Retrain the model", "RAG"], "rows": [["Cost", "high", "low"], ["Update facts", "train again", "change the documents"], ["Shows sources", "no", "yes"]], "widths": [360, 440, 460]}),
]),
dict(title="Three steps", lines=[
 ("RAG stands for Retrieval-Augmented Generation. It has three steps.", {"type": "steps", "items": ["Index", "Retrieve", "Generate"]}),
 ("Step one, index. You split your documents into small chunks and store them so they can be searched.", None),
 ("Step two, retrieve. When a question comes in, you search the chunks and pull out the few that match it best.", None),
 ("Step three, generate. You give those chunks to the language model together with the question, and tell it to answer using only that text.", None),
 ("It's like an open-book exam. The model doesn't need to remember every fact. It needs to find the right page and read it.", {"type": "big", "text": [("An open-book exam", "teal"), ("for the model", "white")]}),
]),
dict(title="The paper", lines=[
 ("The paper is by Patrick Lewis and colleagues, from Facebook AI Research, University College London and New York University, published at NeurIPS 2020.", {"type": "big", "text": [("Retrieval-Augmented Generation", "white"), ("Lewis et al., NeurIPS 2020", "teal")]}),
 ("Their book was Wikipedia. They split it into about 21 million chunks of 100 words each.", {"type": "number", "value": "21M", "label": "Wikipedia chunks of 100 words", "col": "teal"}),
 ("For the search, they used a neural retriever called DPR. For writing the answer, they used a model called BART, with about 400 million parameters.", {"type": "steps", "items": ["Question", "DPR finds chunks", "BART writes answer"]}),
 ("The paper calls the model's own knowledge parametric memory, because it lives in the parameters. Wikipedia is the non-parametric memory, because it's just text you can read, edit or replace.", {"type": "table", "cols": ["Memory", "Where it lives", "Can you edit it?"], "rows": [["Parametric", "model parameters", "only by retraining"], ["Non-parametric", "Wikipedia text", "yes, any time"]], "widths": [380, 460, 440]}),
]),
dict(title="The results", lines=[
 ("On Natural Questions, a test made from real Google search questions, RAG got 44.5 percent exact match. A much bigger model with no retrieval, T5 with 11 billion parameters, got 34.5.", {"type": "bars", "rows": [("RAG", 44.5, "teal"), ("T5, 11B, no retrieval", 34.5, "muted")], "max": 50, "fmt": "{:g}", "title": "Natural Questions, exact match"}),
 ("On WebQuestions, it was 45.2 against 37.4. So a smaller model that can look things up beat a model more than 15 times its size that had to remember everything.", {"type": "bars", "rows": [("RAG", 45.2, "teal"), ("T5, 11B, no retrieval", 37.4, "muted")], "max": 50, "fmt": "{:g}", "title": "WebQuestions, exact match"}),
 ("Then there's the human test from the start of the video. The researchers asked RAG and BART to write Jeopardy style questions. People judged RAG more factual in 42.7 percent of cases, and BART in 7.1 percent.", {"type": "bars", "rows": [("RAG more factual", 42.7, "teal"), ("BART more factual", 7.1, "coral")], "max": 50, "fmt": "{:g}%"}),
]),
dict(title="Swapping the book", lines=[
 ("This is the part I like most. The researchers built two indexes, one from Wikipedia in 2016 and one from 2018. Then they asked about world leaders who changed between those years.", {"type": "big", "text": [("Swap the book,", "white"), ("not the model", "teal")]}),
 ("With the 2016 index, the model answered 70 percent of the 2016 leaders correctly. With the 2018 index, it got 68 percent of the 2018 leaders.", {"type": "table", "cols": ["Index", "2016 leaders", "2018 leaders"], "rows": [["Wikipedia 2016", "70%", "4%"], ["Wikipedia 2018", "12%", "68%"]], "widths": [440, 380, 380], "hl": [0, 1], "step": 0.4}),
 ("But when the index didn't match the year, accuracy dropped to 12 and 4 percent.", None),
 ("What does that mean? You can update what the model knows just by swapping the documents. No retraining at all. That's exactly why companies like RAG.", {"type": "big", "text": [("Update the documents,", "white"), ("no retraining", "teal")]}),
]),
dict(title="Code: the documents", lines=[
 ("Now let's build it. Open rag.py from the GitHub link. It uses only the Python standard library, so there's nothing to install.", {"type": "code", "file": "rag.py", "size": 30, "lines": ["# RAG from scratch in plain Python", "import argparse, json, math, os, re, urllib.request", "from collections import Counter", "", "# 1. Index   2. Retrieve   3. Generate"]}),
 ("For our documents, I used the README files from my own code repository: the DeepConvLSTM project, AI vs ML vs DL, the EDA workflow and the AI agent. So our RAG will answer questions about my other videos.", {"type": "bullets", "items": [("01-deepconvlstm.md", "teal"), ("02-ai-ml-dl.md", "amber"), ("03-eda-workflow.md", "coral"), ("04-react-agent.md", "teal")], "title": "docs/"}),
 ("You can point it at your own folder of notes instead with the docs option.", TERM("$ python rag.py --docs my_lecture_notes")),
]),
dict(title="Code: index", lines=[
 ("The chunk function splits each document into pieces of about 80 words, keeping paragraphs together. Our four documents give 25 chunks.", {"type": "code", "file": "rag.py", "size": 30, "lines": ["def chunk(text, size=80):", "    # keep paragraphs together, about 80 words each", "    for para in text.split(\"\\n\\n\"):", "        ...", "", "index = Index(load_docs(\"docs\"))   # 25 chunks"], "hl": [0, 5]}),
 ("To search them, I used TF-IDF. It's an old and simple method. Each chunk gets a score for each word.", {"type": "big", "text": [("TF-IDF", "teal"), ("rare words count more", "white")]}),
 ("A word gets more weight when it's rare across all chunks. In our index, Titanic and CNN score 3.16, because they appear in very few chunks. Model scores only 1.62, because it's everywhere. And very common words like the are removed before we even start.", {"type": "bars", "rows": [("\"Titanic\"", 3.16, "teal"), ("\"CNN\"", 3.16, "teal"), ("\"accuracy\"", 2.47, "amber"), ("\"model\"", 1.62, "coral")], "max": 3.5, "fmt": "{:g}", "title": "IDF weight in our 25-chunk index"}),
 ("The paper used a neural retriever, which understands meaning better. TF-IDF only matches words. But it's easy to understand, and it works surprisingly well for a first version.", None),
]),
dict(title="Code: retrieve", lines=[
 ("The search function turns the question into the same kind of word scores and compares it with every chunk. It returns the top three.", {"type": "code", "file": "rag.py", "size": 30, "lines": ["def search(self, question, k=3):", "    q = self._vec(Counter(tokens(question)))", "    scores = [similarity(q, v) for v in self.vecs]", "    return the top k chunks"], "hl": [2, 3]}),
 ("Let's ask: what accuracy did the small CNN get? The top two chunks come from the AI vs ML vs DL readme, and one of them holds the results table.", TERM("$ python rag.py --question \"What accuracy did the small CNN get?\"", "", "Retrieved:", "  0.23  02-ai-ml-dl.md: Your numbers may differ slightly...", "  0.18  02-ai-ml-dl.md: ## Run it ...", "  0.07  01-deepconvlstm.md: The script prints test accuracy...")),
]),
dict(title="Code: generate", lines=[
 ("The build prompt function is where the real trick is. It puts the three chunks in the prompt, numbers them, and gives the model strict rules.", {"type": "code", "file": "build_prompt()", "size": 30, "lines": ["Answer the question using ONLY the sources below.", "Cite them like [1].", "If the answer is not in the sources, say \"I don't know\".", "", "Sources:", "[1] (02-ai-ml-dl.md) ...", "[2] (02-ai-ml-dl.md) ...", "[3] (01-deepconvlstm.md) ...", "", "Question: What accuracy did the small CNN get?"], "hl": [0, 1, 2]}),
 ("Answer using only these sources. Cite them like this. And if the answer isn't in the sources, say I don't know.", None),
 ("That last rule is important. It gives the model permission not to guess.", {"type": "big", "text": [("\"I don't know\"", "teal"), ("is a good answer", "white")]}),
 ("You can plug in any model. The mock option works offline. It's not a real language model, it just returns the source line that best matches the question, so you can test the pipeline.", {"type": "table", "cols": ["Option", "What it is", "Cost"], "rows": [["mock", "line matcher, for testing", "free, offline"], ["Ollama", "real model on your laptop", "free"], ["OpenAI-style API", "any hosted model", "per use"]], "widths": [400, 540, 320]}),
 ("With Ollama, a free model runs on your own laptop. And any OpenAI-style API works too.", None),
]),
dict(title="Running it", lines=[
 ("First question: what accuracy did the small CNN get? Answer: small CNN, 0.978, with a citation to source 2. That's correct, it's from my AI vs ML vs DL video.", TERM("Question: What accuracy did the small CNN get?", "", "Answer: Small CNN | 0.978 [2]")),
 ("Second: how many passengers are in the Titanic data? 891, from the EDA readme.", TERM("Question: How many passengers are in the Titanic data?", "", "Answer: ... Titanic passenger data ...: 891 passengers, 15 columns. [1]")),
 ("Now a question that isn't in my documents: who won the 2022 World Cup?", TERM("Question: Who won the 2022 World Cup?", "", "Retrieved:", "  0.00  01-deepconvlstm.md ...", "  0.00  01-deepconvlstm.md ...", "  0.00  01-deepconvlstm.md ...", "", "Answer: I don't know")),
 ("Every chunk scores zero, and the answer is I don't know. That's what we want. A RAG system that admits it doesn't know is far more useful than one that guesses.", None),
]),
dict(title="Embeddings", lines=[
 ("Real RAG systems usually replace TF-IDF with embeddings. An embedding turns a piece of text into a list of numbers that captures its meaning.", {"type": "big", "text": [("Embeddings:", "teal"), ("search by meaning", "white")]}),
 ("Texts with similar meanings get similar numbers. So a question about a car can find a chunk that only says vehicle, which TF-IDF would miss.", {"type": "table", "cols": ["Question word", "Chunk word", "TF-IDF", "Embeddings"], "rows": [["car", "vehicle", "no match", "match"], ["salary", "pay", "no match", "match"]], "widths": [340, 320, 280, 300]}),
 ("The chunks' embeddings are stored in a vector database, so the search stays fast even with millions of chunks. The three steps don't change: index, retrieve, generate.", None),
]),
dict(title="Where RAG goes wrong", lines=[
 ("RAG isn't magic. If the retrieval step finds the wrong chunks, the model answers from the wrong text.", {"type": "big", "text": [("Wrong chunks in,", "white"), ("wrong answer out", "coral")]}),
 ("In my experience, many RAG problems are really search problems. Chunks that are too big or too small, or questions that use different words from the documents.", {"type": "bullets", "items": [("chunks too big", "coral"), ("chunks too small", "coral"), ("question uses different words", "amber")]}),
 ("That's why real systems use embeddings, and why it's worth testing your system with questions you already know the answers to.", None),
]),
dict(title="Try this next", lines=[
 ("Here are three things to try with the code.", {"type": "big", "text": [("Try this", "white"), ("with the code", "teal")]}),
 ("First, point it at your own lecture notes and ask questions you know the answers to.", {"type": "bullets", "items": [("Your own notes", "teal")], "step": 0.3}),
 ("Second, change k from 3 to 1, so the model sees only one chunk, and notice when the answers get worse.", {"type": "bullets", "items": [("Your own notes", "teal"), ("k = 1 instead of 3", "amber")], "step": 0}),
 ("Third, run it with Ollama and ask something that isn't in your documents. Check that the model really says I don't know.", {"type": "bullets", "items": [("Your own notes", "teal"), ("k = 1 instead of 3", "amber"), ("Test \"I don't know\"", "coral")], "step": 0}),
]),
dict(title="Recap", lines=[
 ("RAG means: index your documents, retrieve the best chunks for each question, and generate an answer from those chunks only.", {"type": "steps", "items": ["Index", "Retrieve", "Generate"]}),
 ("It's cheaper than retraining, you can update it by changing the documents, and it lets the model show where each answer came from.", None),
 ("The code and the paper link are in the description. Try it on your own lecture notes, or on any folder of text files you have, like meeting notes or a course handbook.", None),
 ("And if you want to see RAG combined with the AI agent from my earlier video, tell me in the comments. Subscribe for more AI explained simply.", {"type": "end", "text": "AI & data explained simply + code"}),
]),
]
CONTENT = dict(title="RAG Explained", say=SAY, scenes=SCENES)
