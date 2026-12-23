from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model

model = init_chat_model("ollama:qwen2.5-coder:7b")


class QuizState(TypedDict):
    answer: str
    attempts: int


def ask(state: QuizState):
    answer = input("What does print(len(a)) output? ")

    return {
        "answer": answer.strip(),
        "attempts": state["attempts"] + 1
    }


def give_hint(state: QuizState):
    prompt = f"""
    Consider this Python question:

    a = [1, 2]
    b = a
    b.append(3)
    print(len(a))

    User's incorrect answer: {state["answer"]}
    Attempt number: {state["attempts"]}

    Provide a helpful one-line hint.
    Do not reveal the correct answer.
    """

    response = model.invoke(prompt)

    print("Hint:", response.content)

    return {}


def decide(state: QuizState):
    if state["answer"] == "3" or state["attempts"] >= 3:
        return "finish"

    return "hint"

# now connect these functions using lang-graph
# create the graph
builder = StateGraph(QuizState)

# register our nodes
builder.add_node("ask", ask)
builder.add_node("hint", give_hint)

# create edge
builder.add_edge(START, "ask")

builder.add_conditional_edges("ask", decide, {
    "hint": "hint",
    "finish": END
})

# after hint node, go to ask node
builder.add_edge("hint", "ask")

# compile method makes our graph ready for the execution
quiz = builder.compile()



print("""
a = [1, 2]
b = a
b.append(3)

print(len(a))
""")

result = quiz.invoke({
    "answer": "",
    "attempts": 0
})


if result["answer"] == "3":
    print("Correct! Attempts:", result["attempts"])
else:
    print("The correct answer is 3.")