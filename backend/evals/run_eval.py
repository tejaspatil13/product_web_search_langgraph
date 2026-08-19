import json

from graphs.graph import chat_graph

from evals.evaluator import evaluate_result

from utils.logger import get_logger


logger = get_logger(__name__)


# ============================================================
# TEST QUERIES
# ============================================================

TEST_QUERIES = [

    "Who is the Prime Minister of India?",

    "What is the capital of France?",

    "What is artificial intelligence?",

    "What is the latest news about SpaceX?",

    "Who is the CEO of Microsoft?"
]


# ============================================================
# RUN EVALUATION
# ============================================================

def run_evaluation():

    all_results = []

    for index, query in enumerate(
        TEST_QUERIES,
        1
    ):

        print("\n")
        print("=" * 70)
        print(f"EVALUATION {index}")
        print("=" * 70)

        print(f"Query: {query}")

        logger.info(
            f"[EVAL] Starting evaluation {index}"
        )

        # ----------------------------------------------------
        # Initial state
        # ----------------------------------------------------

        state = {
            "query": query,
            "route": "",
            "search_results": [],
            "response": ""
        }

        # ----------------------------------------------------
        # Run LangGraph
        # ----------------------------------------------------

        config = {
            "configurable": {
                "thread_id": f"eval-{index}"
            }
        }

        result = chat_graph.invoke(
            state,
            config=config
        )

        # ----------------------------------------------------
        # Evaluate result
        # ----------------------------------------------------

        evaluation = evaluate_result(
            query,
            result
        )

        all_results.append(
            evaluation
        )

        # ----------------------------------------------------
        # Display answer
        # ----------------------------------------------------

        print("\nFINAL ANSWER:")
        print(result.get("response", ""))

        print("\nRESULTS:")
        print(
            "Search results:",
            evaluation["result_count"]
        )

        print(
            "Context characters:",
            evaluation["context_characters"]
        )

        print(
            "Input tokens:",
            evaluation["input_tokens"]
        )

        print(
            "Output tokens:",
            evaluation["output_tokens"]
        )

        print(
            "Total tokens:",
            evaluation["total_tokens"]
        )

    # ========================================================
    # SAVE RESULTS
    # ========================================================

    with open(
        "evals/evaluation_results.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            all_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n")
    print("=" * 70)
    print("EVALUATION COMPLETE")
    print("=" * 70)

    print(
        f"Total queries evaluated: "
        f"{len(all_results)}"
    )

    print(
        "Results saved to: "
        "evals/evaluation_results.json"
    )


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    run_evaluation()