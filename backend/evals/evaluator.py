from utils.logger import get_logger


logger = get_logger(__name__)


def evaluate_result(
    query,
    result
):
    """
    Evaluate one chatbot result.

    This is the basic evaluation layer.
    LLM-based judging will be added later.
    """

    search_results = result.get(
        "search_results",
        []
    )

    answer = result.get(
        "response",
        ""
    )

    # --------------------------------------------------------
    # Search metrics
    # --------------------------------------------------------

    result_count = len(search_results)

    context_characters = sum(
        len(item.get("content", ""))
        for item in search_results
    )

    # --------------------------------------------------------
    # Token information
    # --------------------------------------------------------

    input_tokens = result.get(
        "input_tokens",
        0
    )

    output_tokens = result.get(
        "output_tokens",
        0
    )

    total_tokens = input_tokens + output_tokens

    # --------------------------------------------------------
    # Evaluation result
    # --------------------------------------------------------

    evaluation = {
        "query": query,
        "result_count": result_count,
        "context_characters": context_characters,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "answer": answer
    }

    logger.info(
        f"[EVAL] Query: {query}"
    )

    logger.info(
        f"[EVAL] Results: {result_count}"
    )

    logger.info(
        f"[EVAL] Context characters: "
        f"{context_characters}"
    )

    logger.info(
        f"[EVAL] Input tokens: "
        f"{input_tokens}"
    )

    logger.info(
        f"[EVAL] Output tokens: "
        f"{output_tokens}"
    )

    logger.info(
        f"[EVAL] Total tokens: "
        f"{total_tokens}"
    )

    return evaluation