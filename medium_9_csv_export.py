"""Средняя сложность, задание 9: Экспорт данных в CSV."""

import csv
import sqlite3

DB_NAME = "medium_9.db"
CSV_NAME = "employees.csv"


def main():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            position TEXT NOT NULL,
            salary REAL NOT NULL
        )
        """
    )

    employees = [
        ("Иванов Иван Иванович", "Инженер", 85000),
        ("Петрова Анна Сергеевна", "Менеджер", 95000),
        ("Сидоров Алексей Петрович", "Аналитик", 105000),
        ("Кузнецова Мария Андреевна", "Разработчик", 130000),
    ]
    cur.executemany(
        "INSERT INTO employees (full_name, position, salary) VALUES (?, ?, ?)",
        employees,
    )
    conn.commit()

    # Читаем все данные из таблицы
    cur.execute("SELECT id, full_name, position, salary FROM employees")
    rows = cur.fetchall()
    headers = [description[0] for description in cur.description]

    # Экспорт в CSV
    with open(CSV_NAME, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

    print(f"Экспортировано {len(rows)} записей в файл '{CSV_NAME}'.")
    print(f"Заголовки: {headers}")

    conn.close()


if __name__ == "__main__":
    main()
