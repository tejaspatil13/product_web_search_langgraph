import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

from utils.logger import get_logger


load_dotenv()

logger = get_logger(__name__)


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


GROQ_MODEL = os.getenv(
    "GROQ_MODEL"
)

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)


def get_llm():

    # Groq first
    if GROQ_API_KEY:

        logger.info("Using Groq")

        return ChatGroq(
            api_key=GROQ_API_KEY,
            model=GROQ_MODEL,
            temperature=0
        )

    # OpenAI second
    if OPENAI_API_KEY:

        logger.info("Using OpenAI")

        return ChatOpenAI(
            api_key=OPENAI_API_KEY,
            model=OPENAI_MODEL,
            temperature=0
        )

    # No API key
    logger.error("No LLM API key found")

    raise ValueError(
        "Please set GROQ_API_KEY or OPENAI_API_KEY in .env"
    )