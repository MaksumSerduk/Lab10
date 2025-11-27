import matplotlib.pyplot as plt
import numpy as np

# 1. Дані для візуалізації (на основі World Bank, 2010-2019 рр.
# Показник: School enrollment, secondary (% gross)
INDICATOR_NAME = "Валовий показник охоплення учнів середньою освітою (%)"
COUNTRY_DATA = {
    "Україна": [98.14, 96.12, 99.48, 99.43, 98.30, 90.50, 88.55, 86.79, 85.83, 84.46],
    "США": [np.nan, np.nan, np.nan, 96.19, 96.92, 97.65, 98.77, 98.95, 99.28, 100.06]
}
YEARS = np.array([2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019])


# Примітка: np.nan використовується для пропущених даних у США за 2010-2012 рр.


# 2.1. Графік динаміки (лінійний)

def plot_line_chart():
    """Будує лінійний графік динаміки показника для обох країн."""

    plt.figure(figsize=(12, 7))

    # Графік для України
    plt.plot(YEARS, COUNTRY_DATA["Україна"],
             label='Україна',
             color='#0057B8',  # Синій колір
             linestyle='-',  # Суцільна лінія
             linewidth=3,
             marker='o')  # Додаємо маркери для кращої видимості точок

    # Графік для США
    plt.plot(YEARS, COUNTRY_DATA["США"],
             label='США',
             color='#D7203A',  # Червоний колір
             linestyle='-',  # Суцільна лінія
             linewidth=3,
             marker='s')  # Додаємо маркери-квадрати

    # Оформлення
    plt.title(f'Динаміка показника: {INDICATOR_NAME} (2010-2019)', fontsize=16, fontweight='bold')

    plt.xlabel('Рік', fontsize=14)
    plt.ylabel('Значення показника (%)', fontsize=14)

    plt.xticks(YEARS)  # Відображення всіх років на осі X
    plt.grid(True, linestyle='--', alpha=0.6)

    # Легенда
    plt.legend(loc='lower left', fontsize=12)

    plt.tight_layout()
    plt.show()


#  2.2. Стовпчаста діаграма (з введенням користувача)

def plot_bar_chart():
    """
    Будує стовпчасту діаграму для обраної користувачем країни.
    Відображаються значення показника за весь доступний період.
    """

    print("\n Побудова стовпчастої діаграми ")
    available_countries = list(COUNTRY_DATA.keys())
    print(f"Доступні країни: {', '.join(available_countries)}")

    # Запит країни від користувача
    country_name = input("Введіть назву країни для побудови діаграми: ").strip()

    if country_name not in available_countries:
        print(f" Країна '{country_name}' не знайдена в даних. Спробуйте ще раз.")
        return

    data = COUNTRY_DATA[country_name]

    # Видаляємо NaN (якщо є) для чистоти відображення на стовпчастій діаграмі
    # Наприклад, США має NaN за перші 3 роки.
    valid_years = YEARS[~np.isnan(data)]
    valid_data = np.array(data)[~np.isnan(data)]

    if valid_data.size == 0:
        print(f" Для країни '{country_name}' відсутні дані.")
        return

    plt.figure(figsize=(10, 6))

    # Побудова стовпчастої діаграми
    bars = plt.bar(valid_years, valid_data,
                   color='#FFC300',  # Жовтий/помаранчевий колір
                   width=0.8)  # Ширина стовпців

    # Додавання значень над стовпцями
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.5,
                 f'{yval:.2f}%',
                 ha='center', va='bottom', fontsize=10)

    # Оформлення
    plt.title(f'Стовпчаста діаграма: {INDICATOR_NAME}\n{country_name} (2010-2019)',
              fontsize=16, fontweight='bold')

    plt.xlabel('Рік', fontsize=14)
    plt.ylabel('Значення показника (%)', fontsize=14)

    plt.xticks(valid_years)
    plt.ylim(min(valid_data) - 5, max(valid_data) + 5)  # Налаштування діапазону осі Y
    plt.grid(axis='y', linestyle='--', alpha=0.6)

    plt.tight_layout()
    plt.show()


#  3. Запуск програми

if __name__ == "__main__":
    print("Візуалізація даних Світового Банку (2010-2019) ")

    # 2.1. Побудова лінійного графіку
    plot_line_chart()

    # 2.2. Побудова стовпчастої діаграми (потребує введення користувача)
    plot_bar_chart()