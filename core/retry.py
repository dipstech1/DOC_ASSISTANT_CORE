from core.config import MAX_RETRIES
from core.errors import RetryableError
from random import random

import time


def with_retry(fn):
    def wrapper(*args, **kwargs):
        for attempt in range(MAX_RETRIES):
            try:
                return fn(*args, **kwargs)
            except RetryableError as e:
                if attempt == MAX_RETRIES - 1:
                    raise
                sleep = (2 ** attempt) + random()
                print(f"[Retrying] {e} after {sleep : .2f}s")
                time.sleep(sleep)
            except Exception as e:
                print("Exception: ", str(e))
    return wrapper