from langgraph.graph import StateGraph, START, END

from graphs.state import ChatState
from graphs.router import router

from agents.search_agent import search_agent
from agents.general_agent import general_agent
from agents.product_agent import product_agent


from memory.checkpointer import checkpointer

from utils.logger import get_logger


logger = get_logger(__name__)


# ============================================================
# CREATE GRAPH
# ============================================================

builder = StateGraph(ChatState)


# ============================================================
# NODES
# ============================================================

builder.add_node("router", router)
builder.add_node("search_agent", search_agent)
builder.add_node("product_agent",product_agent)
builder.add_node("general_agent", general_agent)


# ============================================================
# EDGES
# ============================================================

builder.add_edge(START, "router")

# ROUTER → SEARCH or GENERAL
builder.add_conditional_edges(
    "router",
    lambda state: state["route"],
        {
        "search": "search_agent",
        "product": "product_agent",
        "general": "general_agent",
        }
    
)


# SEARCH → GENERAL
builder.add_edge("search_agent", "general_agent")
# PRODUCT → GENERAL
builder.add_edge("product_agent","general_agent")
# GENERAL → END
builder.add_edge("general_agent", END)


# ============================================================
# COMPILE GRAPH
# ============================================================

chat_graph = builder.compile(
    checkpointer=checkpointer
)


logger.info("[GRAPH] LangGraph compiled successfully")