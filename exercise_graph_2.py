from typing import TypedDict, List
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name: str
    operator: str
    values: List[int]
    result: str


def process_values(state: AgentState) -> AgentState:
    """Node that processes list of values with dynamic operators"""

    if state["operator"] == "+":
        print("operator is plus")
        return {"result": f"Hi {state['name']}, the sum of your values is {sum(state['values'])}"}
    elif state["operator"] == "-":
        diffs = [y - x for x, y in zip(state["values"][:-1], state["values"][1:])]
        return {
            "result": f"Hi {state['name']}, the difference of your values is {diffs}"
        }
    else:
        raise TypeError(f"Operator '{state['operator']}' is not supported.")


graph = StateGraph(AgentState)
graph.add_node("process_values", process_values)
graph.set_entry_point("process_values")
graph.set_finish_point("process_values")

app = graph.compile()

from IPython.display import Image, display
graph_image = app.get_graph().draw_mermaid_png()

with open("images/graph_ex2.png", "wb") as f:
    f.write(graph_image)

answers = app.invoke({"operator": "+", "name": "Eduardo", "values": [1,2,3]})  
print(answers)

answers2 = app.invoke({"operator": "-", "name": "Edrico", "values": [2,4,5]})  
print(answers2)
