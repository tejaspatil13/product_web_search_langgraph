import os
import requests
from langchain_core.tools import tool


from utils.logger import get_logger
from dotenv import load_dotenv


logger = get_logger(__name__)

load_dotenv()

PRODUCT_API_URL = os.getenv("PRODUCT_API_URL")


@tool
def search_products(query: str):
    """
    Search products using the product search API.
    """

    url = f"{PRODUCT_API_URL}/search"

    payload = {
        "query": query,
        "category_name": "",
        "subcategory_name": "",
        "manufacturer_name": "",
        "userId": 0
    }

    logger.info("[PRODUCT TOOL] Started")
    logger.info(f"[PRODUCT TOOL] API URL: {url}")
    logger.info(f"[PRODUCT TOOL] Query: {query}")

    try:

        response = requests.post(
            url,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        logger.info(
            f"[PRODUCT TOOL] API status: {response.status_code}"
        )

        logger.info("[PRODUCT TOOL] Search completed")

        return data

    except requests.exceptions.Timeout:

        logger.error(
            "[PRODUCT TOOL] API request timed out"
        )

        return {
            "error": "Product API request timed out"
        }

    except requests.exceptions.RequestException as e:

        logger.error(
            f"[PRODUCT TOOL] API request failed: {e}"
        )

        return {
            "error": str(e)
        }

    except ValueError:

        logger.error(
            "[PRODUCT TOOL] Invalid JSON response"
        )

        return {
            "error": "Invalid JSON response from Product API"
        }