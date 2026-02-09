import json
from pathlib import Path
import time

# ==================== Book ====================
class Book:
    def __init__(self, title, author, genre, year, book_id=None):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.book_id = book_id

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "year": self.year,
            "book_id": self.book_id
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data.get("title"),
            author=data.get("author"),
            genre=data.get("genre"),
            year=data.get("year"),
            book_id=data.get("book_id")
        )

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year}) - {self.genre}"


# ==================== Storage ====================
class Storage:
    def __init__(self, filepath):
        self.filepath = Path(filepath)

    def load_books(self):
        if not self.filepath.exists():
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, Exception) as e:
            print(f"Warning: Could not load or parse {self.filepath}. Starting fresh. Error: {e}")
            return []

    def save_books(self, books_data):
        try:
            self.filepath.parent.mkdir(parents=True, exist_ok=True)
            with open(self.filepath, "w", encoding="utf-8") as file:
                json.dump(books_data, file, indent=2)
            return True
        except Exception as e:
            print(f"Error saving books: {e}")
            return False


# ==================== Book Manager ====================
class BookManager:
    def __init__(self, data_path="data/books.json"):
        self.storage = Storage(data_path)
        self.books = []
        self.load_books()

    def load_books(self):
        books_data = self.storage.load_books()
        self.books = [Book.from_dict(data) for data in books_data]

    def save_books(self):
        books_data = [book.to_dict() for book in self.books]
        self.storage.save_books(books_data)

    def add_book(self, title, author, genre, year):
        new_id = max([book.book_id for book in self.books if book.book_id is not None] + [0]) + 1
        book = Book(title, author, genre, year, new_id)
        self.books.append(book)
        self.save_books()
        return book

    def list_books(self):
        return self.books

    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_author(self, author):
        return [book for book in self.books if author.lower() in book.author.lower()]

    def search_by_genre(self, genre):
        return [book for book in self.books if genre.lower() == book.genre.lower()]

    def delete_book(self, book_id):
        original_length = len(self.books)
        self.books = [book for book in self.books if book.book_id != book_id]
        if len(self.books) < original_length:
            self.save_books()
            return True
        return False

    def get_book_stats(self):
        if not self.books:
            return {"total": 0, "genres": {}, "authors": {}}

        genres = {}
        authors = {}

        for book in self.books:
            genres[book.genre] = genres.get(book.genre, 0) + 1
            authors[book.author] = authors.get(book.author, 0) + 1

        return {"total": len(self.books), "genres": genres, "authors": authors}


# ==================== User Interface ====================
def display_menu():
    print("\n" + "=" * 50)
    print("       📚 BOOK MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add a new book")
    print("2. List all books")
    print("3. Search by title")
    print("4. Search by author")
    print("5. Search by genre")
    print("6. Delete a book")
    print("7. View statistics")
    print("8. Exit")
    print("=" * 50)


def add_book_interface(manager):
    print("\n--- Add a New Book ---")
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    genre = input("Enter genre: ").strip()
    year_str = input("Enter publication year: ").strip()

    if not title or not author:
        print("❌ Title and author are required!")
        return

    try:
        year = int(year_str)
    except ValueError:
        print("❌ Invalid year! Please enter a number.")
        return

    book = manager.add_book(title, author, genre, year)
    print(f"\n✅ Book added successfully: {book}")


def list_books_interface(manager):
    books = manager.list_books()
    if not books:
        print("\n📚 No books found in the library.")
        return

    print(f"\n📚 Found {len(books)} book(s):")
    print("-" * 50)
    for book in books:
        print(f"[ID: {book.book_id}] {book}")


def search_interface(manager, search_type):
    query = input(f"\nEnter {search_type} to search: ").strip()

    if search_type == "title":
        books = manager.search_by_title(query)
    elif search_type == "author":
        books = manager.search_by_author(query)
    elif search_type == "genre":
        books = manager.search_by_genre(query)

    if not books:
        print(f"\n❌ No books found matching '{query}'")
        return

    print(f"\n✅ Found {len(books)} book(s):")
    print("-" * 50)
    for book in books:
        print(f"[ID: {book.book_id}] {book}")


def delete_book_interface(manager):
    list_books_interface(manager)
    if not manager.books:
        return

    try:
        book_id = int(input("\nEnter book ID to delete: ").strip())
    except ValueError:
        print("❌ Invalid ID! Please enter a number.")
        return

    if manager.delete_book(book_id):
        print(f"✅ Book with ID {book_id} deleted successfully!")
    else:
        print(f"❌ Book with ID {book_id} not found!")


def statistics_interface(manager):
    stats = manager.get_book_stats()
    print("\n📊 Library Statistics")
    print("-" * 50)
    print(f"Total Books: {stats['total']}")

    if stats["genres"]:
        print("\nBooks by Genre:")
        for genre, count in sorted(stats["genres"].items(), key=lambda x: x[1], reverse=True):
            print(f"  • {genre}: {count}")

    if stats["authors"]:
        print("\nBooks by Author:")
        for author, count in sorted(stats["authors"].items(), key=lambda x: x[1], reverse=True):
            print(f"  • {author}: {count}")


def main_loop():
    manager = BookManager()
    print("\n🎉 Welcome to the Book Management System!")

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_book_interface(manager)
        elif choice == "2":
            list_books_interface(manager)
        elif choice == "3":
            search_interface(manager, "title")
        elif choice == "4":
            search_interface(manager, "author")
        elif choice == "5":
            search_interface(manager, "genre")
        elif choice == "6":
            delete_book_interface(manager)
        elif choice == "7":
            statistics_interface(manager)
        elif choice == "8":
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1-8.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main_loop()
