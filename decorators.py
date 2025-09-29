import time
from functools import wraps

def logger(func):
    """Декоратор для логирования вызовов функций"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызов функции {func.__name__} с аргументами: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"Функция {func.__name__} вернула: {result}")
        return result
    return wrapper

def timer(func):
    """Декоратор для замера времени выполнения функции"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Функция {func.__name__} выполнена за {end_time - start_time:.6f} секунд")
        return result
    return wrapper

def validate_range(min_val, max_val):
    """Декоратор для валидации входных параметров"""
    def decorator(func):
        @wraps(func)
        def wrapper(x):
            if not (min_val <= x <= max_val):
                raise ValueError(f"Аргумент {x} должен быть в диапазоне [{min_val}, {max_val}]")
            return func(x)
        return wrapper
    return decorator

def cache_results(func):
    """Декоратор для кэширования результатов вычислений"""
    cache = {}
    @wraps(func)
    def wrapper(x):
        if x in cache:
            print(f"Используется кэшированный результат для x={x}")
            return cache[x]
        result = func(x)
        cache[x] = result
        return result
    return wrapper