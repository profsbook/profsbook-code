"""
RAG from scratch in plain Python: make a language model answer from YOUR documents.

Based on: Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", NeurIPS 2020.
https://arxiv.org/abs/2005.11401

Three steps:
    1. Index    split your documents into small chunks
    2. Retrieve find the chunks that best match the question
    3. Generate give those chunks to the model and ask it to answer from them only

Run it:
    python rag.py                                   # mock model, offline, no key
    python rag.py --question "What dataset does the DeepConvLSTM code use?"
    python rag.py --llm ollama --model llama3.2     # free, local
    python rag.py --docs my_notes_folder            # your own .md or .txt files

Only the Python standard library is used. The example documents are the READMEs of this repo.
"""
import argparse, json, math, os, re, urllib.request
from collections import Counter

# ---------------------------------------------------------------- 1. Index
def load_docs(folder):
    docs = {}
    for name in sorted(os.listdir(folder)):
        if name.endswith((".md", ".txt")):
            docs[name] = open(os.path.join(folder, name), encoding="utf-8").read()
    return docs

def chunk(text, size=80):
    """Split into chunks of about `size` words. Paragraphs stay whole unless one is very long."""
    chunks, current, n = [], [], 0
    for para in re.split(r"\n\s*\n", text.strip()):
        words = len(para.split())
        if current and n + words > size:
            chunks.append("\n\n".join(current)); current, n = [], 0
        current.append(para); n += words
    if current: chunks.append("\n\n".join(current))
    return chunks

STOP = set("a an the and or of to in on for is are was were be it this that with as by at from what which how does do did i you your my our".split())

def tokens(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]

class Index:
    """TF-IDF search: words that are rare across chunks count more than common ones."""
    def __init__(self, docs, size=80):
        self.chunks = [(name, c) for name, text in docs.items() for c in chunk(text, size)]
        self.tf = [Counter(tokens(c)) for _, c in self.chunks]
        df = Counter(w for tf in self.tf for w in tf)
        n = len(self.chunks)
        self.idf = {w: math.log((1 + n) / (1 + d)) + 1 for w, d in df.items()}
        self.vecs = [self._vec(tf) for tf in self.tf]

    def _vec(self, tf):
        v = {w: c * self.idf.get(w, 0) for w, c in tf.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / norm for w, x in v.items()}

    # ------------------------------------------------------------ 2. Retrieve
    def search(self, question, k=3):
        q = self._vec(Counter(tokens(question)))
        scores = [sum(q[w] * v.get(w, 0) for w in q) for v in self.vecs]
        best = sorted(range(len(scores)), key=lambda i: -scores[i])[:k]
        return [(scores[i], *self.chunks[i]) for i in best]

# ---------------------------------------------------------------- 3. Generate
def build_prompt(question, hits):
    context = "\n\n".join(f"[{i + 1}] ({name}) {text}" for i, (_, name, text) in enumerate(hits))
    return ("Answer the question using ONLY the sources below. Cite them like [1]. "
            "If the answer is not in the sources, say \"I don't know\".\n\n"
            f"Sources:\n{context}\n\nQuestion: {question}\nAnswer:")

def ollama_llm(model, url="http://localhost:11434"):
    def call(prompt):
        body = json.dumps({"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0}}).encode()
        req = urllib.request.Request(url + "/api/generate", data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["response"].strip()
    return call

def openai_compatible_llm(model, base_url, api_key):
    def call(prompt):
        body = json.dumps({"model": model, "temperature": 0, "messages": [{"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=body,
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["choices"][0]["message"]["content"].strip()
    return call

def mock_llm(prompt):
    """No model at all: returns the source line that shares the most words with the question.
    It shows the pipeline works offline. Use Ollama or an API to get a written answer."""
    question = prompt.rsplit("Question: ", 1)[1].split("\nAnswer:")[0]
    q = set(tokens(question))
    best, best_key = "I don't know", (0, 0)
    sources = prompt.split("Sources:\n", 1)[1].rsplit("\n\nQuestion:", 1)[0]
    for m in re.finditer(r"\[(\d+)\] \([^)]*\) (.*?)(?=\n\n\[\d+\] \(|\Z)", sources, re.S):
        text = re.sub(r"\n(?![|\-#\d`\n])", " ", m.group(2))   # rejoin soft-wrapped lines
        for line in re.split(r"\n|(?<=[.!?])\s+", text):
            line = re.sub(r"[#*`]", "", line).strip(" |")
            words = set(tokens(line))
            overlap = len(q & words)
            key = (overlap / math.sqrt(1 + len(words)), overlap)   # many shared words, short line
            if overlap and key > best_key:
                best, best_key = f"{line} [{m.group(1)}]", key
    return best

def rag(question, index, llm, k=3, verbose=True):
    hits = index.search(question, k)
    if verbose:
        print(f"Question: {question}\n\nRetrieved:")
        for score, name, text in hits:
            print(f"  {score:.2f}  {name}: {' '.join(text.split())[:80]}...")
    answer = llm(build_prompt(question, hits))
    if verbose:
        print(f"\nAnswer: {answer}")
    return answer, hits

def main():
    p = argparse.ArgumentParser(description="RAG in plain Python")
    p.add_argument("--question", default="What accuracy did the small CNN get?")
    p.add_argument("--docs", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs"))
    p.add_argument("--llm", choices=["mock", "ollama", "openai"], default="mock")
    p.add_argument("--model", default="llama3.2")
    p.add_argument("--base-url", default="https://api.openai.com/v1")
    p.add_argument("--k", type=int, default=3)
    a = p.parse_args()
    index = Index(load_docs(a.docs))
    print(f"Indexed {len(index.chunks)} chunks from {a.docs}\n")
    llm = {"mock": lambda: mock_llm, "ollama": lambda: ollama_llm(a.model),
           "openai": lambda: openai_compatible_llm(a.model, a.base_url, os.environ.get("OPENAI_API_KEY", ""))}[a.llm]()
    rag(a.question, index, llm, a.k)

if __name__ == "__main__":
    main()
