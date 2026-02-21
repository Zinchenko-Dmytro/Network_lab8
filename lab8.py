import requests
import random


def main():
    # 1. Генератор випадкових чисел від 1 до 100
    random_id = random.randint(1, 100)  # [cite: 311]

    # 2. Робимо API динамічним за допомогою змінної [cite: 312, 313]
    url = f"https://anapioficeandfire.com/api/characters/{random_id}"

    try:
        # 3. Отримуємо дані [cite: 3]
        response = requests.get(url)
        response.raise_for_status()

        # 4. Парсимо JSON в об'єкт
        data = response.json()

        # 5. Вивід результатів у консоль
        print(f"ID персонажа: {random_id}")
        print(f"Ім'я: {data.get('name') or 'Невідомо'}")
        print(f"Стать: {data.get('gender') or 'Невідомо'}")
        print(f"Культура: {data.get('culture') or 'Невідомо'}")

    except Exception as e:
        print(f"Виникла помилка: {e}")


if __name__ == "__main__":
    main()