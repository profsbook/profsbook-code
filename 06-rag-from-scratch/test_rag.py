"""Quick checks: python test_rag.py"""
import os
from rag import Index, load_docs, chunk, rag, mock_llm, build_prompt

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")

def test_chunk():
    parts = chunk("one two three\n\nfour five\n\nsix", size=4)
    assert parts == ["one two three", "four five\n\nsix"]

def test_retrieval():
    idx = Index(load_docs(DOCS))
    _, name, _ = idx.search("Titanic passengers missing deck", k=1)[0]
    assert name == "03-eda-workflow.md"

def test_answers():
    idx = Index(load_docs(DOCS))
    ans, _ = rag("What accuracy did the small CNN get?", idx, mock_llm, verbose=False)
    assert "0.978" in ans
    ans, _ = rag("Who won the 2022 World Cup?", idx, mock_llm, verbose=False)
    assert ans == "I don't know"

def test_prompt_rules():
    p = build_prompt("q?", [(1.0, "a.md", "text")])
    assert "ONLY the sources" in p and "[1] (a.md) text" in p

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok", name)
