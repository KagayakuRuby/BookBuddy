def log_method_call(func):
    """Decorator for logging method calls"""
    def wrapper(*args, **kwargs):
        print(f"📝 Calling: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"✅ Finished: {func.__name__}")
        return result
    return wrapper

def retry_on_error(max_retries=3):
    """Decorator for retrying on error"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise e
                    print(f"🔄 Retrying {func.__name__}... (Attempt {attempt + 1})")
            return None
        return wrapper
    return decorator