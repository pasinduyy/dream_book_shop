from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Book:
    # Represents one cleaned row from the book dataset.
    title: str
    author: str
    publication_date: str
    language: str
    publisher: str
    isbn: Optional[str]
    bnb_id: str
    publication_year: Optional[int] = None
