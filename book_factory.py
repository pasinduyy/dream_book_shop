from typing import Mapping, Any

from book import Book


class BookFactory:
    @staticmethod
    def from_row(row: Mapping[str, Any]) -> Book:
        # Empty ISBN values are stored as None in the Book object.
        isbn = row.get("isbn")
        return Book(
            title=str(row.get("book", "")),
            author=str(row.get("author", "")),
            publication_date=str(row.get("publication_date", "")),
            language=str(row.get("language", "")),
            publisher=str(row.get("publisher", "")),
            isbn=None if isbn == "" else isbn,
            bnb_id=str(row.get("bnb_id", "")),
            publication_year=row.get("publication_year"),
        )
