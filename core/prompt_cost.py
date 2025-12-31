from core.config import GEMINI_TOKEN_RANGE, MAX_OUTPUT_TOKENS
from core.token_utils import count_token

def calculate_cost(input_token:float, output_token:float, input_price:float, output_price:float) -> float:
    return (
        (input_token/GEMINI_TOKEN_RANGE) * input_price
        +
        (output_token/GEMINI_TOKEN_RANGE) * output_price
    )


def estimate_prompt_cost(text:str, pricing:dict, max_output_token = MAX_OUTPUT_TOKENS):
    input_tokens = count_token(text)
    return calculate_cost(input_tokens,max_output_token, pricing['input'], pricing['output'])
