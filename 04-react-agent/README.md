# 04 · Build an AI agent from scratch in Python (no frameworks): ReAct

Code for the ProfsBook video **"Build an AI Agent From Scratch in Python (No Frameworks) | ReAct Explained + Free Code"**
Video: https://www.youtube.com/watch?v=is1Mwnd1If4 (live Sun 13 Dec)

One file, about 200 lines, standard library only. No LangChain, no LlamaIndex, no agent framework.

Paper: Yao et al., *ReAct: Synergizing Reasoning and Acting in Language Models*, ICLR 2023. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629)

## Run it
```bash
python react_agent.py                     # mock model: offline, no key, shows the loop
python test_react_agent.py                # quick checks
```
With a real model (free, runs on your laptop):
```bash
# install Ollama from ollama.com, then
ollama pull llama3.2
python react_agent.py --llm ollama --model llama3.2
python react_agent.py --llm ollama --question "What is 17% of 2,340?"
```
With any OpenAI-style API (OpenAI, Groq, Together, LM Studio):
```bash
export OPENAI_API_KEY=your_key
python react_agent.py --llm openai --base-url https://api.groq.com/openai/v1 --model llama-3.1-8b-instant
```
Set `USE_WIKIPEDIA=1` to let the search tool fall back to the free Wikipedia summary API.

## How it works
| Part | What it does |
|---|---|
| Tools | Plain Python functions: `search` (offline notes, optional Wikipedia) and `calculate` (safe arithmetic, no `eval`) |
| Prompt | Tool list, the rules, and one worked example (the Apple Remote question from the paper) |
| LLM | Any function that takes text and returns text: mock, Ollama or an OpenAI-style API |
| Loop | Model writes `Thought` and `Action`, our code runs the tool and adds `Observation`, repeat until `finish[...]` |

Two details matter more than they look:
1. We stop the model at `Observation:` and cut anything after it, so it can't make up its own tool results.
2. `max_steps` stops a confused model from looping forever.

## Mock output
```
Thought: I need the height of the Eiffel Tower first.
Action: search[Eiffel Tower]
Observation: ... It is 330 metres tall including its antennas.
Thought: The Eiffel Tower is 330 metres. Now I need the Statue of Liberty.
Action: search[Statue of Liberty]
Observation: ... it is 93 metres tall.
Thought: The statue is 93 metres. I should subtract to get the difference.
Action: calculate[330 - 93]
Observation: 237
Thought: The difference is 237 metres.
Action: finish[The Eiffel Tower, by 237 metres]
```
The mock model is scripted. It only knows the demo questions and is there so you can test the loop. Use Ollama or an API to watch a real model reason.

## Results from the paper (PaLM-540B)
| Task | Result |
|---|---|
| ALFWorld (household tasks) | ReAct 71% success vs Act-only 45% vs BUTLER 37% |
| WebShop (online shopping) | ReAct 40.0% success vs Act-only 30.1% vs IL+RL 28.7% |
| HotpotQA (exact match) | ReAct 27.4, CoT 29.4, best mix ReAct then CoT-SC 35.1 |
| FEVER (accuracy) | ReAct 60.9 vs CoT 56.3, best mix CoT-SC then ReAct 64.6 |

Failure cases on HotpotQA: chain-of-thought hallucinated in 56% of its failures, ReAct in 0%.

## Try this next
1. Add a third tool, for example `weather[city]` or a tool that reads a CSV file.
2. Ask a question that needs three searches and watch where a small model gets stuck.
3. Remove the worked example from the prompt and compare how often the model writes a valid action.
