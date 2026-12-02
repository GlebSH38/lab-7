"""Повышенная сложность, задание 9: Асинхронный доступ (databases).

Библиотека databases позволяет выполнять SQL-запросы асинхронно
(async/await), что полезно в высоконагруженных приложениях.
"""

import asyncio

import databases
import sqlalchemy

DB_URL = "sqlite:///hard_9.db"

metadata = sqlalchemy.MetaData()

notes = sqlalchemy.Table(
    "notes",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("text", sqlalchemy.String(200), nullable=False),
    sqlalchemy.Column("completed", sqlalchemy.Boolean, default=False),
)

# Синхронный движок нужен только для создания таблиц
engine = sqlalchemy.create_engine(DB_URL)
metadata.create_all(engine)

database = databases.Database(DB_URL)


async def create_note(text: str):
    query = notes.insert().values(text=text, completed=False)
    note_id = await database.execute(query)
    return note_id


async def get_notes():
    query = notes.select()
    return await database.fetch_all(query)


async def complete_note(note_id: int):
    query = notes.update().where(notes.c.id == note_id).values(completed=True)
    await database.execute(query)


async def delete_note(note_id: int):
    query = notes.delete().where(notes.c.id == note_id)
    await database.execute(query)


async def main():
    await database.connect()

    # Асинхронная вставка нескольких записей параллельно
    ids = await asyncio.gather(
        create_note("Сделать лабораторную работу №7"),
        create_note("Изучить sqlite3 и SQLAlchemy"),
        create_note("Разобраться с asyncio"),
    )
    print(f"Добавлены заметки с id: {list(ids)}")

    # Отметить первую заметку выполненной
    await complete_note(ids[0])

    # Асинхронное чтение
    all_notes = await get_notes()
    print("\nВсе заметки:")
    for note in all_notes:
        status = "✔" if note.completed else "✘"
        print(f"  [{status}] #{note.id} {note.text}")

    # Удаление
    await delete_note(ids[2])
    print(f"\nУдалена заметка #{ids[2]}. Осталось: {len(await get_notes())} заметки.")

    await database.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
