from fastapi import FastAPI
from pydantic import BaseModel

from langchain_core.messages import HumanMessage
from fastapi.middleware.cors import CORSMiddleware
from utils.safeguard import check_input_safety


from graphs.graph import chat_graph

from utils.logger import get_logger


logger = get_logger(__name__)


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# REQUEST
# ============================================================

class ChatRequest(BaseModel):

    query: str
    session_id: str


# ============================================================
# CHAT
# ============================================================

@app.post("/chat")
def chat(request: ChatRequest):

    logger.info("==============================")
    logger.info("[CHAT] New request")
    logger.info(f"[CHAT] Session ID: {request.session_id}")
    logger.info(f"[CHAT] Query: {request.query}")


    # ========================================================
    # SAFEGUARD
    # ========================================================

    is_safe, safety_response = check_input_safety(
        request.query
    )


    # ========================================================
    # BLOCK UNSAFE REQUEST
    # ========================================================

    if not is_safe:

        logger.warning(
            "[SAFEGUARD] Unsafe request blocked"
        )

        return {
            "response": safety_response,
            "products": [],
            "search_results": []
        }


    logger.info(
        "[SAFEGUARD] Request passed safety check"
    )

    # Initial LangGraph state
    state = {
        "messages": [
        HumanMessage(content=request.query)
    ],
        "query": request.query,
        "route": "",
        "products": [],
        
        "search_results": [],
        "response": ""
    }

    # LangGraph memory configuration
    config = {
        "configurable": {
            "thread_id": request.session_id
        }
    }

    # Run graph
    result = chat_graph.invoke(
        state,
        config=config
    )

    logger.info("[CHAT] Graph completed")

    logger.info(
        f"[CHAT] Final response: "
        f"{result['response']}"
    )

    

    logger.info("==============================")

    return {
        "response": result["response"],
        "products": result.get("products", []),
        
        "search_results": result.get("search_results", [])
        
    }