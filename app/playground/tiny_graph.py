from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class S(TypedDict):
    q: str
    a: str


def respond(state: S) -> dict:
    return {"a": f"You asked: {state['q']}"}


builder = StateGraph(S)
builder.add_node("respond", respond)
builder.add_edge(START, "respond")
builder.add_edge("respond", END)
app = builder.compile()

if __name__ == "__main__":
    print(app.invoke({"q": "hello", "a": ""}))
