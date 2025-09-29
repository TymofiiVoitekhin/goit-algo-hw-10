import numpy as np
import random
import matplotlib.pyplot as plt
from scipy.integrate import quad


# Визначення функції та межі інтегрування
def f(x):
    return x ** 2

a = 0  # Ліва межа
b = 2  # Права межа

y_min = 0 # Нижня межа
y_max = 5 # Верхня межа

def is_inside(func, x, y):
    return func(x) >= y


def monte_carlo_method(number_of_poins):
    # Обчислення
    points = [(random.uniform(a, b), random.uniform(y_min, y_max)) for _ in range(number_of_poins)]
    N = len(points)

    M = len([point for point in points if is_inside(f, point[0], point[1])])
    square = M/N * y_max * b
    print("Приблизна площа визначена методом Монте-Карло:", square)

    result, error = quad(f, a, b)
    print("Приблизна площа визначена методом quad:", result, "похибка:", error)

    # Графік
    # Створення діапазону значень для x
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # Створення графіка
    fig, ax = plt.subplots()

    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2)
    points_x, points_y = zip(*points)
    ax.scatter(points_x, points_y, c='green', s=5, alpha=0.3)


    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.75)

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')

    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
    plt.grid()
    plt.show()

if __name__ == "__main__":
    monte_carlo_method(1_000_000)