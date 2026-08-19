from tools.product_tool import search_products

from models.schemas import Product

from utils.logger import get_logger


logger = get_logger(__name__)


def product_agent(state):

    query = state["query"]

    logger.info("[PRODUCT AGENT] Started")
    logger.info(f"[PRODUCT AGENT] Query: {query}")

    # ========================================================
    # CALL PRODUCT TOOL
    # ========================================================

    result = search_products.invoke({
        "query": query
    })

    logger.info("[PRODUCT AGENT] Product API response received")

    # ========================================================
    # EXTRACT PRODUCTS
    # ========================================================

    products = []

    for category_group in result.get("Products", []):

        if not isinstance(category_group, dict):
            continue

        for category_products in category_group.values():

            if not isinstance(category_products, list):
                continue

            products.extend(category_products)

    logger.info(
        f"[PRODUCT AGENT] Total products received: "
        f"{len(products)}"
    )

    # ========================================================
    # TAKE FIRST 5 PRODUCTS
    # ========================================================

    products = products[:5]

    logger.info(
        f"[PRODUCT AGENT] Selecting first "
        f"{len(products)} products"
    )

    # ========================================================
    # PYDANTIC VALIDATION + TRIMMING
    # ========================================================

    validated_products = []

    for product in products:

        validated_product = Product.model_validate(product)

        validated_products.append(
            validated_product.model_dump()
        )

    # ========================================================
    # STORE IN STATE
    # ========================================================

    state["products"] = validated_products
    

    logger.info(
        f"[PRODUCT AGENT] Products stored in state: "
        f"{len(validated_products)}"
    )

    return state