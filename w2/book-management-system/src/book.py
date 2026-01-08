"""
Book class - Represents a single book in the system.
"""


class Book:
    def __init__(self, title, author, genre, year, book_id=None):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.book_id = book_id

    def to_dict(self):
        """Convert book to dictionary for JSON storage."""
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "year": self.year,
            "book_id": self.book_id
        }

    @classmethod
    def from_dict(cls, data):
        """Create Book instance from dictionary."""
        return cls(
            title=data.get("title"),
            author=data.get("author"),
            genre=data.get("genre"),
            year=data.get("year"),
            book_id=data.get("book_id")
        )

    def __str__(self):
        """String representation of the book."""
        return f"'{self.title}' by {self.author} ({self.year}) - {self.genre}"

    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}', genre='{self.genre}', year={self.year})"
