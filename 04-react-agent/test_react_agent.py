"""Quick checks: python test_react_agent.py"""
from react_agent import calculator, search, react, mock_llm, ACTION_RE


def test_calculator():
    assert calculator("330 - 93") == "237"
    assert calculator("17% of 2,340") == "397.8"
    assert calculator("2^10") == "1024"
    assert calculator("__import__('os')").startswith("Calculator error")


def test_search():
    assert "Front Row" in search("Apple Remote")
    assert "Could not find" in search("Mars rover")


def test_parser():
    m = ACTION_RE.search("Thought: x\nAction: search[Front Row]")
    assert m.group(1) == "search" and m.group(2) == "Front Row"


def test_loop():
    ans, steps = react("Which is taller, the Eiffel Tower or the Statue of Liberty, and by how many metres?", mock_llm(), verbose=False)
    assert ans == "The Eiffel Tower, by 237 metres" and steps == 4
    ans, _ = react("What is 17% of 2,340?", mock_llm(), verbose=False)
    assert ans == "397.8"


def test_bad_action_and_max_steps():
    calls = []
    def broken(prompt):
        calls.append(prompt)
        return "Thought: I will just talk."
    ans, steps = react("anything", broken, max_steps=3, verbose=False)
    assert ans is None and steps == 3 and "Invalid action" in calls[-1]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok", name)
