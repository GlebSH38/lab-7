"""Повышенная сложность, задание 2: CRUD через ORM (SQLAlchemy).

CRUD — Create, Read, Update, Delete.
"""

from sqlalchemy import Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

DB_URL = "sqlite:///hard_2.db"


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    year: Mapped[int] = mapped_column(Integer)

    def __repr__(self):
        return f"Book(id={self.id}, title={self.title!r}, author={self.author!r}, year={self.year})"


def main():
    engine = create_engine(DB_URL, echo=False)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        # CREATE — добавление записей
        books = [
            Book(title="Война и мир", author="Лев Толстой", year=1869),
            Book(title="Преступление и наказание", author="Фёдор Достоевский", year=1866),
            Book(title="Мастер и Маргарита", author="Михаил Булгаков", year=1967),
        ]
        session.add_all(books)
        session.commit()
        print("CREATE: добавлены книги:")
        for book in books:
            print(" ", book)

        # READ — чтение записей
        stmt = select(Book).where(Book.year > 1900)
        print("\nREAD: книги, изданные после 1900 года:")
        for book in session.scalars(stmt):
            print(" ", book)

        # UPDATE — обновление записи
        book = session.scalar(select(Book).where(Book.title == "Война и мир"))
        book.year = 1868
        session.commit()
        print("\nUPDATE: изменён год издания:")
        print(" ", book)

        # DELETE — удаление записи
        book = session.scalar(select(Book).where(Book.author == "Фёдор Достоевский"))
        session.delete(book)
        session.commit()
        print("\nDELETE: удалена книга Достоевского.")

        # Итоговое состояние таблицы
        print("\nИтоговое содержимое таблицы:")
        for book in session.scalars(select(Book)):
            print(" ", book)


if __name__ == "__main__":
    main()
