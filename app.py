from langgraph.graph import StateGraph
from langgraph.graph import END

from agents.agent_state import AgentState
import agents.researcher_agent as researcher
import agents.coding_agent as coder
import agents.review_agent as reviewer

builder = StateGraph(AgentState)

builder.add_node("researcher", researcher.researcher)
builder.add_node("coder", coder.coder)
builder.add_node("reviewer", reviewer.reviewer)

builder.set_entry_point("researcher")

builder.add_edge("researcher", "coder")
builder.add_edge("coder", "reviewer")
builder.add_edge("reviewer", END)

graph = builder.compile()

query = input("Enter your project request: ").strip()

if not query:
    raise ValueError("Project request cannot be empty")

result = graph.invoke({"query": query})

print(result)
