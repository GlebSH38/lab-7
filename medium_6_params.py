"""Средняя сложность, задание 6: Использовать параметры запроса.

Параметризованные запросы (placeholders) защищают от SQL-инъекций
и позволяют безопасно подставлять пользовательские данные.
"""

import sqlite3

DB_NAME = "medium_6.db"


def main():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL
        )
        """
    )

    # Вставка с параметрами (знаки вопроса — placeholders)
    products = [
        ("Хлеб", 45.50, 20),
        ("Молоко", 89.90, 15),
        ("Сыр", 650.00, 5),
        ("Яблоки", 120.00, 30),
    ]
    cur.executemany(
        "INSERT INTO products (title, price, quantity) VALUES (?, ?, ?)",
        products,
    )

    # SELECT с параметром: товары дешевле заданной цены
    max_price = 200.0
    cur.execute("SELECT title, price FROM products WHERE price < ?", (max_price,))
    print(f"Товары дешевле {max_price} руб.:")
    for title, price in cur.fetchall():
        print(f"  {title} — {price} руб.")

    # UPDATE с параметрами: изменить количество конкретного товара
    cur.execute(
        "UPDATE products SET quantity = ? WHERE title = ?",
        (50, "Хлеб"),
    )

    # Именованные параметры (словарь)
    cur.execute(
        "SELECT * FROM products WHERE title = :title AND quantity >= :min_qty",
        {"title": "Хлеб", "min_qty": 10},
    )
    print("\nРезультат запроса с именованными параметрами:")
    print(" ", cur.fetchone())

    conn.commit()
    conn.close()


if __name__ == "__main__":
    main()
