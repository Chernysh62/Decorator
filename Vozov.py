def limit_calls(max_calls):
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            if count >= max_calls:
                raise RuntimeError(f"Превышен лимит вызовов: {max_calls}")
            count += 1
            return func(*args, **kwargs)
        return wrapper
    return decorator

@limit_calls(3)
def say_hello(name):
    print(f"Привет, {name}!")

say_hello("Аня")
say_hello("Боря")
say_hello("Вася")
say_hello("Галя")