from datetime import datetime

import strawberry


@strawberry.type
class Author:
    id: int
    name: str
    email: str
    bio: str | None = None
    created_at: datetime

    @strawberry.field
    def books(self) -> list["Book"]:  # noqa: UP037
        from app.data import books_db

        return [book for book in books_db if book.author_id == self.id]


@strawberry.input
class CreateAuthorInput:
    name: str
    email: str
    bio: str | None = None


@strawberry.type
class Book:
    id: int
    title: str
    isbn: str
    published_year: int
    page_count: int
    author_id: int

    @strawberry.field
    def author(self) -> Author | None:
        from app.data import authors_db

        return next(
            (author for author in authors_db if author.id == self.author_id), None
        )


@strawberry.input
class CreateBookInput:
    title: str
    isbn: str
    published_year: int
    page_count: int
    author_id: int


@strawberry.input
class UpdateBookInput:
    title: str | None = None
    isbn: str | None = None
    published_year: int | None = None
    page_count: int | None = None
