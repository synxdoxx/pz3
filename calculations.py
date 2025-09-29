def linear_function(x):
    """Линейная функция1"""
    return 2*x + 1

def quadratic_function(x):
    """Квадратичная функция"""
    return x**2

def trigonometric_function(x):
    """Тригонометрическая функция"""
    import math
    return math.sin(x)

def logarithmic_function(x):
    """Логарифмическая функция"""
    import math
    if x <= -1:
        raise ValueError("Аргумент должен быть больше -1")
    return math.log(x + 1)

def rational_function(x):
    """Рациональная функция"""
    if x == -2:
        raise ValueError("Деление на ноль")
    return 1/(x + 2)

AVAILABLE_FUNCTIONS = {
    '1': ('Линейная функция', linear_function),
    '2': ('Квадратичная функция', quadratic_function),
    '3': ('Тригонометрическая функция', trigonometric_function),
    '4': ('Логарифмическая функция', logarithmic_function),
    '5': ('Рациональная функция', rational_function)
}