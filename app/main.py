from datetime import datetime

import strawberry as sb
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from app.models import Author, Book, CreateAuthorInput, CreateBookInput

# Sample data for demonstration
authors_db = [
    Author(
        id=1,
        name="George Orwell",
        email="george@orwell.com",
        bio="English novelist and critic",
        created_at=datetime(2020, 1, 15),
    ),
    Author(
        id=2,
        name="Ray Bradbury",
        email="ray@bradbury.com",
        bio="American author and screenwriter",
        created_at=datetime(2020, 3, 10),
    ),
]
books_db = [
    Book(
        id=1,
        title="1984",
        isbn="978-0-452-28423-4",
        published_year=1949,
        page_count=328,
        author_id=1,
    ),
    Book(
        id=2,
        title="Fahrenheit 451",
        isbn="978-1-451-67331-9",
        published_year=1953,
        page_count=194,
        author_id=2,
    ),
]


@sb.type
class Query:
    @sb.field
    def authors(self) -> list[Author]:
        return authors_db

    @sb.field
    def author(self, id: int) -> Author | None:
        return next((author for author in authors_db if author.id == id), None)

    @sb.field
    def books(self) -> list[Book]:
        return books_db

    @sb.field
    def book(self, id: int) -> Book | None:
        return next((book for book in books_db if book.id == id), None)


@sb.type
class Mutation:
    @sb.mutation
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

    @sb.mutation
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


schema = sb.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)

app = FastAPI(title="Book managament GraphQL API", version="0.1.0")
app.include_router(graphql_app, prefix="/graphql")
