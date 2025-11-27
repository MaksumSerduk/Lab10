import numpy as np
import matplotlib.pyplot as plt


def plot_function_y(x_start, x_end, num_points=500):


    # 1. Створення масиву значень X
    # Використовуємо np.linspace для створення рівномірно розподілених точок на інтервалі [1, 10]
    x = np.linspace(x_start, x_end, num_points)

    # 2. Обчислення значень Y
    # Функція: Y(x) = x^sin(10*x)
    # np.sin обчислює синус кожного елемента в масиві x
    y = x ** np.sin(10 * x)

    # 3. Налаштування та побудова графіка

    # Створення вікна та осей для графіку
    plt.figure(figsize=(10, 6))  # Задаємо розмір вікна (ширина=10, висота=6 дюймів)

    # Побудова графіка
    plt.plot(
        x,  # Значення по осі X
        y,  # Значення по осі Y
        label=r'$Y(x) = x^{\sin(10x)}$',  # Формула для легенди (r'$...$' використовується для LaTeX-відображення)
        color='blue',  # Задаємо колір (наприклад, синій)
        linestyle='-',  # Суцільний тип лінії (або 'solid')
        linewidth=2.5  # Задаємо товщину лінії
    )

    # 4. Додавання елементів оформлення

    # Назва графіку
    plt.title('Графік функції $Y(x) = x^{\sin(10x)}$ на інтервалі [1, 10]', fontsize=14, color='darkred')

    # Позначення осей
    plt.xlabel('Вісь X', fontsize=12, color='gray')
    plt.ylabel('Вісь Y', fontsize=12, color='gray')

    # Додавання сітки для кращої візуалізації
    plt.grid(True, linestyle='--', alpha=0.6)

    # Вставлення легенди
    plt.legend(loc='upper right', fontsize=10)  # Розміщення легенди

    # 5. Відображення графіку
    plt.show()


#  ЗАПУСК ПРОГРАМИ

# Заданий інтервал x=[1...10]
X_START = 1
X_END = 10

if __name__ == "__main__":
    plot_function_y(X_START, X_END)