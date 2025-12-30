from openai import (
    OpenAI,
    RateLimitError as OpenAIRateLimitError,
    APITimeoutError
)

from core.config import (
    GEMINI_KEY,
    MODEL_GEMINI,
    MODEL_OPENAI,
    REQUEST_TIMEOUT,
    OPEN_AI_KEY
)

from core.errors import (
    RateLimitError,
    TimeoutError,
    NonRetryableError
)

#GEMINI
gemini_client = OpenAI(
    api_key=GEMINI_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def gemini_call(messages, temperature,stream):
    gemini_client = OpenAI(
    api_key=GEMINI_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )
    return gemini_client.chat.completions.create(
            model=MODEL_GEMINI,
            messages=messages,
            temperature=temperature,
            timeout=REQUEST_TIMEOUT,
            stream=stream
    )

def open_ai_call(messages, temperature,stream):
    open_ai_client = OpenAI(
        api_key=OPEN_AI_KEY
    )
    return open_ai_client.chat.completions.create(
            model='gpt-3.5-turbo-0301',
            messages=messages,
            temperature=temperature,
            timeout=REQUEST_TIMEOUT,
            stream=stream
        )

def llm_call(messages, temperature, stream = False):
    try:
        # return open_ai_call(messages, temperature,stream)
        return gemini_call(messages, temperature,stream)
    except OpenAIRateLimitError:
        raise RateLimitError("Rate Limit exceeded")
    except APITimeoutError:
        raise TimeoutError("LLM Request timed out")
    except Exception as e :
        raise NonRetryableError(str(e))