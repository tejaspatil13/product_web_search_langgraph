import os

from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_core.tools import tool

from utils.logger import get_logger


load_dotenv()

logger = get_logger(__name__)

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def search_web(query: str) -> dict:
    """
    Search the web using Tavily and return relevant search results.
    """

    logger.info(f"[SEARCH TOOL] Query: {query}")

    results = tavily_client.search(
        query=query,
        max_results=5
    )

    logger.info(
        f"[SEARCH TOOL] Results received: "
        f"{len(results.get('results', []))}"
    )

    logger.info(
        f"[SEARCH TOOL] Results: {results}"
    )

    return results

