from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    values: List[int]
    name: str
    result: str

def process_values(state: AgentState) -> AgentState:
    """ Node that processes a list of values and generates a result message."""

    state["result"] = f"Hello {state['name']}, the sum of your values is {sum(state['values'])}."
    return state

graph = StateGraph(AgentState)
graph.add_node("value_processor", process_values)
graph.set_entry_point("value_processor")
graph.set_finish_point("value_processor")

app = graph.compile()

from IPython.display import Image, display
graph_image = app.get_graph().draw_mermaid_png()

with open("images/graph_2.png", "wb") as f:
    f.write(graph_image)

answers = app.invoke({"values": [1,2,3,4], "name": "Orlando"})

print(answers)

