"""
A ReAct agent from scratch in plain Python. No LangChain, no LlamaIndex, no agent framework.

Based on: Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models", ICLR 2023.
https://arxiv.org/abs/2210.03629

The whole idea of ReAct fits in one loop:
    Thought   -> the model writes what it thinks it should do next
    Action    -> the model picks a tool and an input, e.g. search[Apple Remote]
    Observation -> our code runs the tool and pastes the result back into the prompt
    ... repeat until the model writes finish[answer]

Run it:
    python react_agent.py                        # mock LLM, works offline, no key needed
    python react_agent.py --llm ollama --model llama3.2
    python react_agent.py --llm openai --base-url https://api.groq.com/openai/v1 --model llama-3.1-8b-instant
    python react_agent.py --question "What is 17% of 2,340?"

Only the Python standard library is used.
"""
import argparse
import ast
import json
import operator
import os
import re
import urllib.parse
import urllib.request

# ---------------------------------------------------------------------------
# 1. Tools. A tool is just a Python function that takes a string and returns a string.
# ---------------------------------------------------------------------------

# A small offline knowledge base, so the demo runs without internet.
# The first two entries follow the example in Figure 1 of the ReAct paper.
LOCAL_KB = {
    "apple remote": "The Apple Remote is a remote control made by Apple. It was first released in 2005 "
                    "and was originally designed to control the Front Row media center program.",
    "front row": "Front Row is a discontinued media center program from Apple for the Mac. "
                 "It could be controlled with an Apple Remote or with the keyboard function keys.",
    "eiffel tower": "The Eiffel Tower is a wrought-iron tower in Paris, France. It is 330 metres tall "
                    "including its antennas.",
    "statue of liberty": "The Statue of Liberty is a statue in New York Harbor. From the ground to the tip "
                         "of the torch, including the pedestal, it is 93 metres tall.",
    "react paper": "ReAct is a method from Princeton University and Google Research, published at ICLR 2023. "
                   "A language model writes reasoning traces and actions in turns, and uses tool results to "
                   "update its plan.",
}


def search(query: str) -> str:
    """Look a topic up. Tries the local knowledge base first, then Wikipedia if USE_WIKIPEDIA=1."""
    key = query.strip().lower()
    for name, text in LOCAL_KB.items():
        if name in key or key in name:
            return text
    if os.environ.get("USE_WIKIPEDIA") == "1":
        return wikipedia_summary(query)
    similar = ", ".join(n.title() for n in LOCAL_KB)
    return f"Could not find [{query}]. Similar: {similar}."


def wikipedia_summary(query: str) -> str:
    """Free Wikipedia REST API, no key needed. Returns the first few sentences of the page."""
    url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(query.strip().replace(" ", "_"))
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "profsbook-react-demo/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.load(r)
        sentences = re.split(r"(?<=[.!?])\s+", data.get("extract", ""))
        return " ".join(sentences[:5]) or f"No summary for [{query}]."
    except Exception as e:  # network errors become an observation the model can react to
        return f"Search failed for [{query}]: {e.__class__.__name__}."


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.Mod: operator.mod, ast.USub: operator.neg, ast.UAdd: operator.pos}


def calculator(expression: str) -> str:
    """Safe arithmetic. We parse the expression ourselves instead of calling eval() on model output."""
    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.operand))
        raise ValueError("only numbers and + - * / ** % ( ) are allowed")
    try:
        expr = expression.replace(",", "").replace("^", "**")
        expr = re.sub(r"([\d.]+)\s*%\s*of\s*([\d.]+)", r"(\1/100*\2)", expr)   # "17% of 2340"
        result = ev(ast.parse(expr, mode="eval"))
        return str(round(result, 6))
    except Exception as e:
        return f"Calculator error: {e}"


TOOLS = {
    "search": (search, "search[topic]: returns a short summary of the topic"),
    "calculate": (calculator, "calculate[expression]: does arithmetic, e.g. calculate[330 - 93]"),
}

# ---------------------------------------------------------------------------
# 2. The prompt. ReAct uses a few worked examples (the paper used one to six).
# ---------------------------------------------------------------------------

EXAMPLE = """Question: What other device besides the Apple Remote can control the program the Apple Remote was first designed for?
Thought: I need to find which program the Apple Remote was designed to control.
Action: search[Apple Remote]
Observation: The Apple Remote is a remote control made by Apple. It was first released in 2005 and was originally designed to control the Front Row media center program.
Thought: The Apple Remote was designed for Front Row. Now I need to find what else can control Front Row.
Action: search[Front Row]
Observation: Front Row is a discontinued media center program from Apple for the Mac. It could be controlled with an Apple Remote or with the keyboard function keys.
Thought: Front Row can also be controlled with the keyboard function keys. That is the answer.
Action: finish[keyboard function keys]"""


def build_prompt(question: str) -> str:
    tool_lines = "\n".join(f"- {desc}" for _, desc in TOOLS.values())
    return (
        "Answer the question by repeating Thought, Action and Observation steps.\n"
        "Thought: reason about what to do next.\n"
        "Action: one of these tools, written exactly like this:\n"
        f"{tool_lines}\n"
        "- finish[answer]: gives the final answer and stops\n"
        "Write one Thought and one Action, then stop. Never write the Observation yourself.\n\n"
        f"{EXAMPLE}\n\nQuestion: {question}\n"
    )

# ---------------------------------------------------------------------------
# 3. LLM backends. Each one takes the prompt so far and returns the next text.
# ---------------------------------------------------------------------------

def ollama_llm(model: str, url: str = "http://localhost:11434"):
    """Free, local. Install Ollama, run `ollama pull llama3.2`, then use --llm ollama."""
    def call(prompt: str) -> str:
        body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                           "options": {"temperature": 0, "stop": ["Observation:"]}}).encode()
        req = urllib.request.Request(url + "/api/generate", data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["response"]
    return call


def openai_compatible_llm(model: str, base_url: str, api_key: str):
    """Works with any OpenAI-style API: OpenAI, Groq, Together, LM Studio, vLLM and others."""
    def call(prompt: str) -> str:
        body = json.dumps({"model": model, "temperature": 0, "stop": ["Observation:"],
                           "messages": [{"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=body,
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["choices"][0]["message"]["content"]
    return call


def mock_llm():
    """A scripted stand-in for a real model, so you can test the loop with no key and no internet.
    It answers only the demo questions. Swap in Ollama or an API to see a real model reason."""
    def call(prompt: str) -> str:
        q = re.findall(r"Question: (.*)", prompt)[-1].lower()
        steps = prompt.split("Question: ")[-1].count("Action:")
        obs = re.findall(r"Observation: (.*)", prompt.split("Question: ")[-1])
        if "taller" in q:
            if steps == 0:
                return "Thought: I need the height of the Eiffel Tower first.\nAction: search[Eiffel Tower]"
            if steps == 1:
                return "Thought: The Eiffel Tower is 330 metres. Now I need the Statue of Liberty.\nAction: search[Statue of Liberty]"
            if steps == 2:
                return "Thought: The statue is 93 metres. I should subtract to get the difference.\nAction: calculate[330 - 93]"
            return f"Thought: The difference is {obs[-1]} metres.\nAction: finish[The Eiffel Tower, by {obs[-1]} metres]"
        nums = re.findall(r"[\d,.]+%?", q)
        if steps == 0 and nums:
            return f"Thought: This is arithmetic, so I should use the calculator.\nAction: calculate[{' of '.join(nums)}]"
        if steps >= 1 and obs:
            return f"Thought: The calculator returned {obs[-1]}.\nAction: finish[{obs[-1]}]"
        return "Thought: The mock model only knows the demo questions.\nAction: finish[I don't know]"
    return call

# ---------------------------------------------------------------------------
# 4. The ReAct loop. This is the agent.
# ---------------------------------------------------------------------------

ACTION_RE = re.compile(r"Action:\s*(\w+)\[(.*?)\]", re.S)


def react(question: str, llm, max_steps: int = 6, verbose: bool = True):
    prompt = build_prompt(question)
    for step in range(1, max_steps + 1):
        output = llm(prompt).split("Observation:")[0].strip()   # we write observations, not the model
        if verbose:
            print(output)
        prompt += output + "\n"
        m = ACTION_RE.search(output)
        if not m:
            obs = "Invalid action. Use tool[input] or finish[answer]."
        else:
            tool, arg = m.group(1).lower(), m.group(2).strip()
            if tool == "finish":
                if verbose:
                    print(f"\nAnswer after {step} steps: {arg}")
                return arg, step
            fn = TOOLS.get(tool, (None,))[0]
            obs = fn(arg) if fn else f"Unknown tool {tool}. Tools: {', '.join(TOOLS)}, finish."
        if verbose:
            print(f"Observation: {obs}\n")
        prompt += f"Observation: {obs}\n"
    if verbose:
        print("Stopped: reached max_steps without an answer.")
    return None, max_steps


def main():
    p = argparse.ArgumentParser(description="ReAct agent in plain Python")
    p.add_argument("--question", default="Which is taller, the Eiffel Tower or the Statue of Liberty, and by how many metres?")
    p.add_argument("--llm", choices=["mock", "ollama", "openai"], default="mock")
    p.add_argument("--model", default="llama3.2")
    p.add_argument("--base-url", default="https://api.openai.com/v1")
    p.add_argument("--max-steps", type=int, default=6)
    a = p.parse_args()
    if a.llm == "ollama":
        llm = ollama_llm(a.model)
    elif a.llm == "openai":
        llm = openai_compatible_llm(a.model, a.base_url, os.environ.get("OPENAI_API_KEY", ""))
    else:
        llm = mock_llm()
    print(f"Question: {a.question}\n")
    react(a.question, llm, a.max_steps)


if __name__ == "__main__":
    main()
