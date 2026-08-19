from tools.search_tool import search_web
from utils.logger import get_logger


logger = get_logger(__name__)


def search_agent(state):

    query = state["query"]

    logger.info("[SEARCH AGENT] Started")
    logger.info(f"[SEARCH AGENT] Query: {query}")

    # Call LangChain tool
    result = search_web.invoke({
        "query": query
    })

    raw_results = result.get("results", [])

    logger.info(
        f"[SEARCH AGENT] Raw results: {len(raw_results)}"
    )
    
    clean_results = []

    for item in raw_results:

        clean_results.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "content": item.get("content"),
            "score": item.get("score")
        })

    selected_results = clean_results[:3]

    state["search_results"] = selected_results

    logger.info(
        f"[SEARCH AGENT] Results sent to state: "
        f"{len(selected_results)}"
    )

    return state

    # Store results in LangGraph state


