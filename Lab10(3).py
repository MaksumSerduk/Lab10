import json
import os
import matplotlib.pyplot as plt

#  КОНСТАНТИ
DATA_FILENAME = "people_data.json"


#  БАЗОВІ ФУНКЦІЇ ДЛЯ РОБОТИ З JSON

def read_json(filename):
    """Читання JSON файлу."""
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        return []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Помилка декодування JSON у файлі {filename}. Повернення порожнього списку.")
        return []


def write_json(filename, data):
    """Запис JSON у файл."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


#  ФУНКЦІЯ СТВОРЕННЯ ПОЧАТКОВИХ ДАНИХ (для тестування)

def create_initial_data(filename):
    """Створює початковий файл JSON з тестовими даними (n=10) про зріст та стать."""
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        print(f"Створюю початковий файл {filename} з тестовими даними (n=10)...")
        initial_data = [
            {"height": 180.5, "gender": "чоловік"},
            {"height": 165.0, "gender": "жінка"},
            {"height": 175.0, "gender": "чоловік"},
            {"height": 168.2, "gender": "жінка"},
            {"height": 185.7, "gender": "чоловік"},
            {"height": 160.0, "gender": "жінка"},
            {"height": 190.1, "gender": "чоловік"},
            {"height": 172.5, "gender": "жінка"},
            {"height": 178.0, "gender": "чоловік"},
            {"height": 163.5, "gender": "жінка"}
        ]
        write_json(filename, initial_data)
        print("Початкові дані створено.")
    else:
        print(f"Файл {filename} вже існує. Використовую наявні дані.")


# --- ФУНКЦІЯ ВІЗУАЛІЗАЦІЇ (Кругова діаграма) ---

def plot_gender_pie_chart(filename):
    """
    Будує кругову діаграму, що відображає відсоткове співвідношення
    чоловіків та жінок на основі даних із JSON.
    """
    data = read_json(filename)

    if not data:
        print(" Файл порожній або не існує. Неможливо побудувати діаграму.")
        return

    # Рахуємо кількість чоловіків та жінок
    male_count = sum(1 for item in data if item.get('gender') == 'чоловік')
    female_count = sum(1 for item in data if item.get('gender') == 'жінка')

    total_count = male_count + female_count

    if total_count == 0:
        print(" У файлі відсутні дані про стать. Неможливо побудувати діаграму.")
        return

    # Підготовка даних для Matplotlib
    labels = [f'Чоловіки ({male_count} осіб)', f'Жінки ({female_count} осіб)']
    sizes = [male_count, female_count]

    # Вибір кольорів
    colors = ['#007ACC', '#FF7F00']  # Синій та Помаранчевий

    # Створення діаграми
    plt.figure(figsize=(8, 8))

    plt.pie(sizes,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',  # Формат відображення відсотків
            startangle=90,  # Починаємо згори
            shadow=True,
            explode=(0.05, 0))  # Виділяємо сектор "Чоловіки"

    # Заголовок
    plt.title(f'Відсоткове співвідношення за статтю (Всього: {total_count} осіб)', fontsize=16)

    # Встановлення рівного співвідношення сторін для ідеального кола
    plt.axis('equal')

    print("Кругову діаграму побудовано.")
    # Відображення
    plt.show()


#  АВТОМАТИЧНИЙ ЗАПУСК

if __name__ == "__main__":
    # 1. Створення або перевірка даних
    create_initial_data(DATA_FILENAME)

    print("\n Завдання: Побудова кругової діаграми ")

    # 2. Побудова діаграми
    plot_gender_pie_chart(DATA_FILENAME)