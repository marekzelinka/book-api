from datetime import datetime

import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from app.models import Author, Book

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


schema = strawberry.Schema(query=Query)
graphql_app = GraphQLRouter(schema)

app = FastAPI(title="Book managament GraphQL API", version="0.1.0")
app.include_router(graphql_app, prefix="/graphql")
