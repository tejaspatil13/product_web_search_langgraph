from utils.logger import get_logger
from config.settings import get_llm

logger = get_logger(__name__)
llm = get_llm()

def router(state):
    
    
    """
   Route the user's query to exactly one route:

    - general  → normal conversation / general knowledge
    - search   → current, recent, live, external information
    - product  → product search / product discovery / product recommendations

    The router only decides the route.
    It does not call any tools or agents.
    """

    
    #query = state["query"]
    query = state.get("query", "").strip()
    products = state.get("products", [])

    logger.info("[ROUTER] Started")
    logger.info(f"[ROUTER] Query: {query}")

    if not query:
        
        logger.warning("[ROUTER] Empty query")
        state["route"] = "general"
        return state





    prompt = f"""
You are a routing agent for a conversational AI chatbot.

Your job is to classify the user's CURRENT query into exactly
ONE of these three routes:

GENERAL
SEARCH
PRODUCT
============================================================
ROUTE 1: GENERAL
============================================================
Choose GENERAL when:

- The user is having normal conversation.
- The question can be answered without web search.
- The user asks a general knowledge question.
- The user asks about information already present in the
  conversation.
- The user asks about a product that was ALREADY retrieved
  earlier.


Examples:

hi
hello
good morning
how are you?
thank you
can you help me?
what is artificial intelligence?
what is machine learning?
explain recursion
what is Python?


============================================================
ROUTE 2: SEARCH
============================================================

Choose SEARCH when the user needs current, recent, live,
external, or web-based information.

Examples:

what is the latest news about AI?
what happened today in India?
latest cybersecurity trends
current price of gold
who is the current CEO of Microsoft?
what are today's technology news?
what happened recently with OpenAI?


SEARCH RULE:

Choose SEARCH when external/current web information is
required.

Do NOT choose SEARCH simply because the question is
informative.

If the question can be answered from general knowledge,
choose GENERAL.


============================================================
ROUTE 3: PRODUCT
============================================================

Choose PRODUCT when the user wants to retrieve NEW products
from the product catalog/API.

Examples:

show me Pelco cameras
find Pelco cameras
search for security cameras
show me laptops
find Dell laptops
I need a gaming laptop
recommend a laptop
show me phones under 30000
find cameras under 50000
show me Sony cameras
show me another Pelco camera
show me more Pelco cameras
find another camera
find 5 more cameras
show me different Pelco cameras


PRODUCT means that a NEW product retrieval/search is required.


============================================================
VERY IMPORTANT: EXISTING PRODUCT CONTEXT
============================================================

Previously retrieved products:
{products}


If the user asks about a product that was ALREADY retrieved,
choose GENERAL.

Examples:
"Show me Pelco cameras"
→ PRODUCT
"Tell me more about the first one"
→ GENERAL
"What is the price of the first product?"
→ GENERAL
"What is the resolution of the first camera?"
→ GENERAL
"Tell me about the second product"
→ GENERAL
"Which one is the cheapest?"
→ GENERAL
"Compare the first and second products"
→ GENERAL
"Which one would you recommend?"
→ GENERAL
"Tell me more about this camera"
→ GENERAL
"Who is the manufacturer of the first one?"
→ GENERAL

These questions should NOT trigger a new product API call.


============================================================
NEW PRODUCT VS EXISTING PRODUCT
============================================================

This distinction is extremely important.

If the user asks about an EXISTING product:
→ GENERAL
If the user wants NEW products:
→ PRODUCT


Examples:
"Tell me more about the first one"
→ GENERAL
"Show me another Pelco camera"
→ PRODUCT
"Show me more Pelco cameras"
→ PRODUCT
"Find another camera"
→ PRODUCT
"Find 5 more"
→ PRODUCT
"Show me different Pelco cameras"
→ PRODUCT
"Show me Sony cameras instead"
→ PRODUCT

Words such as:

- another
- more
- different
- new
- instead
- find
- search
- show me

usually indicate that a NEW product retrieval is required,
when the user is asking for products.


============================================================
IMPORTANT EXAMPLE
============================================================

Conversation:

User:
Show me Pelco cameras.

Previous products:
[P1, P2, P3, P4, P5]

Current query:
Tell me more about the first one.

Route:
GENERAL


Conversation:

User:
Show me Pelco cameras.

Previous products:
[P1, P2, P3, P4, P5]

Current query:
Show me another Pelco camera.

Route:
PRODUCT


Conversation:

User:
Show me Pelco cameras.

Previous products:
[P1, P2, P3, P4, P5]

Current query:
What is the resolution of the first camera?

Route:
GENERAL


Conversation:
User:
Show me Pelco cameras.

Previous products:
[P1, P2, P3, P4, P5]

Current query:
Find 5 more Pelco cameras.

Route:
PRODUCT


============================================================
ROUTING PRIORITY
============================================================

Follow this priority:

1. If the user wants NEW products
   → PRODUCT

2. If the user asks about an EXISTING retrieved product
   → GENERAL

3. If the user needs current/external web information
   → SEARCH

4. Otherwise
   → GENERAL


============================================================
OUTPUT
============================================================

Return ONLY ONE word:

GENERAL

SEARCH

PRODUCT


Current user query:
{query}
"""
    try:
        response = llm.invoke(prompt)

        route = response.content.strip().upper()

        if route not in {"GENERAL", "SEARCH", "PRODUCT"}:
            logger.warning(
                f"[ROUTER] Invalid LLM route: {route}. "
                "Defaulting to GENERAL."
            )
            route = "GENERAL"

        state["route"] = route.lower()
        logger.info(f"[ROUTER] Selected route: {state['route']}")
        return state

    except Exception as e:
        logger.error(f"[ROUTER] Routing failed: {e}")
        # Safe fallback
        state["route"] = "general"
        return state