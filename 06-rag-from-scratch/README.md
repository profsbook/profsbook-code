# 06 · RAG from scratch in Python: make AI answer from your own documents

Code for the ProfsBook video **"RAG Explained: Make AI Answer From Your Own Documents (Free Python Code)"**
Video: https://www.youtube.com/watch?v=wj0xfPEgB-A

One file, standard library only. No LangChain, no vector database.

Paper: Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020. [arXiv:2005.11401](https://arxiv.org/abs/2005.11401)

## Run it
```bash
python rag.py                                         # mock model: offline, no key
python rag.py --question "What did ReAct score on ALFWorld?"
python rag.py --question "Who won the 2022 World Cup?"   # not in the documents, so: I don't know
python test_rag.py                                    # quick checks
```
With a real model (free, on your laptop):
```bash
ollama pull llama3.2
python rag.py --llm ollama --question "What accuracy did the small CNN get?"
```
Your own notes: put `.md` or `.txt` files in a folder and run `python rag.py --docs that_folder`.

The example documents in `docs/` are the READMEs of this repo, so you can ask questions about the other ProfsBook projects.

## How it works
| Step | What it does | In the code |
|---|---|---|
| Index | Split documents into chunks of about 80 words | `chunk()`, `Index` |
| Retrieve | Score every chunk against the question with TF-IDF and keep the top 3 | `Index.search()` |
| Generate | Put the chunks in the prompt and tell the model to answer only from them, with citations | `build_prompt()` |

The mock model is not a language model. It returns the source line that shares the most words with the question, so you can test the pipeline offline. Use Ollama or an API for a written answer.

## Results from the paper
| Test | RAG | Without retrieval (T5-11B, closed book) |
|---|---|---|
| Natural Questions (exact match) | 44.5 | 34.5 |
| WebQuestions (exact match) | 45.2 | 37.4 |

Human judges found RAG's Jeopardy questions more factual than BART's in 42.7% of cases, and BART's more factual in 7.1%.
Swapping the 2016 Wikipedia index for a 2018 one updated the model's answers about world leaders without retraining.

## Try this next
1. Point `--docs` at your lecture notes and ask questions about them.
2. Change `k` from 3 to 1 and see when answers get worse.
3. Ask something that is not in the documents and check that the model says "I don't know".
