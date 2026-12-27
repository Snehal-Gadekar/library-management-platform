from dataclasses import dataclass, asdict


@dataclass
class Book:
    book_id: str
    title: str
    author: str
    isbn: str
    total_copies: int
    available_copies: int

    def to_dict(self):
        return asdict(self)
