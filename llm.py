import logging
import streamlit as st
from openai import OpenAI, OpenAIError

logger = logging.getLogger(__name__)

DEFAULT_MODEL_NAME = "deepseek/deepseek-v4.1-flash-1017"
AVAILABLE_MODELS = ["phos-m3-14b", "krikri-8b", "deepseek/deepseek-v4.1-flash-1017"]


def get_active_model() -> str:
    """Return the model selected in Streamlit session state, or the default."""
    return st.session_state.get("selected_model", DEFAULT_MODEL_NAME)


def chat_llm(
    messages: list[dict[str, str]],
    api_key: str,
    api_endpoint: str,
    model_name: str | None = None,
    temperature: float = 0.7,"
    max_tokens: int = 8192,
) -> str:
    """Execute a multi-turn chat completion request against an OpenAI-compatible endpoint."""
    if not api_key:
        return "Error: API Key is missing. Please configure the application."

    if not api_endpoint:
        return "Error: API Endpoint is missing."

    resolved_model = model_name or get_active_model()

    try:
        client = OpenAI(
            api_key=api_key,
            base_url=api_endpoint,
        )

        logger.info(f"Sending request to {api_endpoint} using model {resolved_model}")

        response = client.chat.completions.create(
            model=resolved_model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )

        return response.choices[0].message.content

    except OpenAIError as e:
        logger.error(f"OpenAI API Error: {e}")
        return f"API Error: {str(e)}"
    except Exception as e:
        logger.error(f"General Error: {e}")
        return f"An unexpected error occurred: {str(e)}"


def query_llm(
    prompt: str,
    api_key: str,
    api_endpoint: str,
    model_name: str | None = None,
    temperature: float = 0.7,
) -> str:
    """Execute a single-turn chat completion request against an OpenAI-compatible endpoint."""
    return chat_llm(
        [{"role": "user", "content": prompt}],
        api_key,
        api_endpoint,
        model_name=model_name,
        temperature=temperature,
    )
