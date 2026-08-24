from typing import TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    message: str

def personalize_compliment(state: AgentState) -> AgentState:
    """ Node that personalizes a compliment based on the user's name."""
    state['message'] = "You are amazing, " + state["message"] + "!"
    return state

if __name__ == "__main__":
    # Create a state graph with the AgentState type
    graph = StateGraph(AgentState)

    # Add the personalize_compliment node to the graph
    graph.add_node("complimenter", personalize_compliment)

    # Add the start and end
    graph.set_entry_point("complimenter")
    graph.set_finish_point("complimenter")

    app = graph.compile()

    from IPython.display import Image, display
    graph_image = app.get_graph().draw_mermaid_png()

    with open("images/graph_ex1.png", "wb") as f:
        f.write(graph_image)

    result = app.invoke({"message": "Alice"})
    print(result["message"])  # Output: "You are amazing, Alice!"