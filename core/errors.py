class LLMError(Exception):
    pass

class RetryableError(LLMError):
    pass

class NonRetryableError(LLMError):
    pass

class ContextLengthError(NonRetryableError):
    pass

class RateLimitError(RetryableError):
    pass

class TimeoutError(RetryableError):
    pass