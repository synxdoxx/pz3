import calculations as calc
import visualization as vis

print("\nВыберите функцию:")
print("1 - Линейная (2x + 1)")
print("2 - Квадратичная (x² - 4)")
print("3 - Тригонометрическая (sin(x) + cos(x))")
print("4 - Логарифмическая (log(x + 1))")
print("5 - Рациональная (1/(x + 2))")

choice = input("Функция: ")

functions = {
    '1': ("Линейная функция", calc.linear_function),
    '2': ("Квадратичная функция", calc.quadratic_function),
    '3': ("Тригонометрическая функция", calc.trigonometric_function),
    '4': ("Логарифмическая функция", calc.logarithmic_function),
    '5': ("Рациональная функция", calc.rational_function)
}

name, function = functions[choice]

# Ввод параметров
a = float(input("Начало интервала: "))
b = float(input("Конец интервала: "))
step = float(input("Шаг: "))

# Вычисляем точки
x_list = []
y_list = []
x = a

while x <= b:

    y = function(x)
    x_list.append(x)
    y_list.append(y)
    print(f"x={x:.1f}, y={y:.2f}")

    x += step

vis.print_table(x_list, y_list)

x_plot = [x for x, y in zip(x_list, y_list) if y is not None]
y_plot = [y for y in y_list if y is not None]

if x_plot:
    vis.plot_graph(x_plot, y_plot, name, a, b)

