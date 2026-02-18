from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class SimpleState(TypedDict):
    content: str

def adds_hello(state:SimpleState):
    print("---1.düğüm calisiyor")
    return {"content":"Hello"+state["content"]}

def adds_world(state:SimpleState):
    print("----2.dügüm calisti")
    return{"content":state["content"]+"world"}

workflow = StateGraph(SimpleState)
workflow.add_node("node_1",adds_hello)
workflow.add_node("node_2",adds_world)

workflow.add_edges(START,"node_1")
workflow.add_edges("node_1","node_2")
workflow.add_edges("node_2",END)

app=workflow.compile()      