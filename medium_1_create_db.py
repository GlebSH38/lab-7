"""Средняя сложность, задание 1: Создать БД SQLite и таблицу."""

import sqlite3

DB_NAME = "medium_1.db"


def main():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            group_name TEXT NOT NULL,
            grade INTEGER
        )
        """
    )
    conn.commit()

    # Проверка: выводим список таблиц в созданной БД
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cur.fetchall()]
    print(f"База данных '{DB_NAME}' создана.")
    print(f"Таблицы в БД: {tables}")

    conn.close()


if __name__ == "__main__":
    main()
