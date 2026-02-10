def cache(func):
    cache_storage = {}

    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache_storage:
            print("Вычисляем...")
            cache_storage[key] = func(*args, **kwargs)
        else:
            print("Берём из кэша")
        return cache_storage[key]
    return wrapper

@cache
def expensive_calculation(x):
    print("Вычисляем")
    return x * x

print(expensive_calculation(5))
print(expensive_calculation(5))
print(expensive_calculation(10))