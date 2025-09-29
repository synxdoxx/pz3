import matplotlib.pyplot as plt


def plot_graph(x_vector, y_vector, function_name, a, b):
    """Построение графика по векторам X, Y в пределах от a до b"""
    plt.figure(figsize=(10, 6))
    plt.plot(x_vector, y_vector, 'b-', linewidth=2, label=f'f(x) = {function_name}')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()


def print_table(x_vector, y_vector, decimals=4):
    """Вывод таблицы X Y в две строчки с учетом разрядности чисел"""

    # Форматируем заголовки
    header_x = "X:".ljust(15)
    header_y = "Y:".ljust(15)

    # Форматируем значения
    x_str = "".join([f"{x:.{decimals}f}".ljust(15) for x in x_vector])
    y_str = "".join([f"{y:.{decimals}f}".ljust(15) for y in y_vector])

    print(header_x + x_str)
    print(header_y + y_str)
