from typing import TypedDict, List, Any, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage



class ChatState(TypedDict):
    
    messages: Annotated[list[BaseMessage], add_messages]  # Conversation history
    query: str                     # Current user query
    route: str                     # Router decision
    search_results: List[Any]      # Web search results
    products: List[Any]
    
    response: str                  # Final answer