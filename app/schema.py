from datetime import datetime

import strawberry

from app.data import authors_db, books_db
from app.models import Author, Book, CreateAuthorInput, CreateBookInput, UpdateBookInput


@strawberry.type
class Query:
    @strawberry.field
    def authors(self) -> list[Author]:
        return authors_db

    @strawberry.field
    def author(self, id: int) -> Author | None:
        return next((author for author in authors_db if author.id == id), None)

    @strawberry.field
    def books(self) -> list[Book]:
        return books_db

    @strawberry.field
    def book(self, id: int) -> Book | None:
        return next((book for book in books_db if book.id == id), None)


@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_author(self, input: CreateAuthorInput) -> Author:
        new_id = max((author.id for author in authors_db), default=0) + 1
        new_author = Author(
            id=new_id,
            name=input.name,
            email=input.email,
            bio=input.bio,
            created_at=datetime.now(),
        )

        authors_db.append(new_author)

        return new_author

    @strawberry.mutation
    def create_book(self, input: CreateBookInput) -> Book:
        author = next(
            (author for author in authors_db if author.id == input.author_id), None
        )
        if not author:
            raise Exception(f"Author with ID {input.author_id!r} not found")

        new_id = max((book.id for book in books_db), default=0) + 1
        new_book = Book(
            id=new_id,
            title=input.title,
            isbn=input.isbn,
            published_year=input.published_year,
            page_count=input.page_count,
            author_id=input.author_id,
        )

        books_db.append(new_book)

        return new_book

    @strawberry.mutation
    def update_book(self, id: int, input: UpdateBookInput) -> Book:
        book = next((book for book in books_db if book.id == id), None)
        if not book:
            raise Exception(f"Book with ID {id!r} not found")

        for field, value in strawberry.asdict(input).items():
            if value is not None:
                setattr(book, field, value)

        return book


schema = strawberry.Schema(query=Query, mutation=Mutation)
