from typing import Dict, TypedDict
from langgraph.graph import StateGraph 


# Create our agent state - shared data structure to keep track of
# information as application runs (across nodes)
class AgentState(TypedDict): #our state schema
    message: str

def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a greeting message to the state."""
    state['message'] = "Hey " + state["message"] + "! How are you?"
    return state


if __name__ == "__main__":
    # Create a state graph with the AgentState type
    graph = StateGraph(AgentState)

    # Add the greeting_node to the graph
    graph.add_node("greeter",greeting_node)

    # Add the start and end
    graph.set_entry_point("greeter")
    graph.set_finish_point("greeter")

    app = graph.compile()

    from IPython.display import Image, display
    graph_image = app.get_graph().draw_mermaid_png()

    with open("images/graph.png", "wb") as f:
        f.write(graph_image)

    result = app.invoke({"message": "John"})
    print(result["message"])  # Output: "Hey John! How are you?"
