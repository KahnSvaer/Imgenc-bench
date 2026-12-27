from functools import wraps
import time


def timer(func):
    """Measure execution time and return `(result, elapsed_seconds)`."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        return result, elapsed
    return wrapper
