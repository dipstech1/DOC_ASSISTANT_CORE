import tiktoken
from core.config import MAX_INPUT_TOKEN,ENCODING_MODEL
from core.errors import ContextLengthError

encoder = tiktoken.encoding_for_model(ENCODING_MODEL)

def count_token(text:str) -> int:
    encoded_txt =  encoder.encode(text)
    return len(encoded_txt)

def validate_context(prompt:str) -> bool:
    tokens = count_token(prompt)
    print("I/P token: ", tokens)
    if tokens > MAX_INPUT_TOKEN:
        raise ContextLengthError(f"Context length too large {tokens} tokens")
    
    return True
