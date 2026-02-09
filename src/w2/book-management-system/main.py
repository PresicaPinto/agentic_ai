"""
Book Management System - Main Application
A CLI-based book management system similar to movie_agent
"""

import json
from pathlib import Path
import sys
from book import Book
from storage import Storage

sys.path.insert(0, str(Path(__file__).parent.absolute()))

class BookManager:
    """Manages book operations - similar to MovieAgent"""

    def __init__(self, data_path="data/books.json"):
        self.storage = Storage(data_path)
        self.books = []
        self.load_books()

    def load_books(self):
        """Load books from storage"""
        books_data = self.storage.load_books()
        self.books = [Book.from_dict(data) for data in books_data]
        return self.books

    def save_books(self):
        """Save books to storage"""
        books_data = [book.to_dict() for book in self.books]
        return self.storage.save_books(books_data)

    def add_book(self, title, author, genre, year):
        """Add a new book"""
        # Generate simple ID based on number of books
        book_id = len(self.books) + 1
        book = Book(title, author, genre, year, book_id)
        self.books.append(book)
        self.save_books()
        return book

    def list_books(self):
        """List all books"""
        return self.books

    def search_by_title(self, title):
        """Search books by title"""
        return [
            book for book in self.books
            if title.lower() in book.title.lower()
        ]

    def search_by_author(self, author):
        """Search books by author"""
        return [
            book for book in self.books
            if author.lower() in book.author.lower()
        ]

    def search_by_genre(self, genre):
        """Search books by genre"""
        return [
            book for book in self.books
            if genre.lower() == book.genre.lower()
        ]

    def delete_book(self, book_id):
        """Delete a book by ID"""
        original_length = len(self.books)
        self.books = [book for book in self.books if book.book_id != book_id]
        if len(self.books) < original_length:
            self.save_books()
            return True
        return False

    def get_book_stats(self):
        """Get statistics about books"""
        if not self.books:
            return {
                "total": 0,
                "genres": {},
                "authors": {}
            }

        genres = {}
        authors = {}

        for book in self.books:
            # Count genres
            if book.genre in genres:
                genres[book.genre] += 1
            else:
                genres[book.genre] = 1

            # Count authors
            if book.author in authors:
                authors[book.author] += 1
            else:
                authors[book.author] = 1

        return {
            "total": len(self.books),
            "genres": genres,
            "authors": authors
        }


# ==================== CLI INTERFACE ==================== #

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("       📚 BOOK MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add a new book")
    print("2. List all books")
    print("3. Search by title")
    print("4. Search by author")
    print("5. Search by genre")
    print("6. Delete a book")
    print("7. View statistics")
    print("8. Exit")
    print("="*50)


def add_book_interface(manager):
    """Interface for adding a book"""
    print("\n--- Add a New Book ---")
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    genre = input("Enter genre: ").strip()
    year = input("Enter publication year: ").strip()

    if not title or not author:
        print("❌ Title and author are required!")
        return

    try:
        year = int(year)
    except ValueError:
        print("❌ Invalid year! Using current year.")
        year = 2024

    book = manager.add_book(title, author, genre, year)
    print(f"\n✅ Book added successfully: {book}")


def list_books_interface(manager):
    """Interface for listing books"""
    books = manager.list_books()
    if not books:
        print("\n📚 No books found in the library.")
        return

    print(f"\n📚 Found {len(books)} book(s):")
    print("-" * 50)
    for book in books:
        print(f"[ID: {book.book_id}] {book}")


def search_interface(manager, search_type):
    """Interface for searching books"""
    if search_type == "title":
        query = input("\nEnter title to search: ").strip()
        books = manager.search_by_title(query)
    elif search_type == "author":
        query = input("\nEnter author to search: ").strip()
        books = manager.search_by_author(query)
    elif search_type == "genre":
        query = input("\nEnter genre to search: ").strip()
        books = manager.search_by_genre(query)
    else:
        return

    if not books:
        print(f"\n❌ No books found matching '{query}'")
        return

    print(f"\n✅ Found {len(books)} book(s):")
    print("-" * 50)
    for book in books:
        print(f"[ID: {book.book_id}] {book}")


def delete_book_interface(manager):
    """Interface for deleting a book"""
    list_books_interface(manager)
    book_id = input("\nEnter book ID to delete: ").strip()

    try:
        book_id = int(book_id)
        if manager.delete_book(book_id):
            print(f"✅ Book with ID {book_id} deleted successfully!")
        else:
            print(f"❌ Book with ID {book_id} not found!")
    except ValueError:
        print("❌ Invalid ID! Please enter a number.")


def statistics_interface(manager):
    """Interface for displaying statistics"""
    stats = manager.get_book_stats()

    print("\n📊 Library Statistics")
    print("-" * 50)
    print(f"Total Books: {stats['total']}")

    if stats['genres']:
        print("\nBooks by Genre:")
        for genre, count in sorted(stats['genres'].items(), key=lambda x: x[1], reverse=True):
            print(f"  • {genre}: {count}")

    if stats['authors']:
        print("\nBooks by Author:")
        for author, count in sorted(stats['authors'].items(), key=lambda x: x[1], reverse=True):
            print(f"  • {author}: {count}")


def main():
    """Main application loop"""
    # Initialize BookManager
    manager = BookManager()

    print("\n🎉 Welcome to the Book Management System!")
    print("Your personal library manager - organize your books efficiently!")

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
            print("\n👋 Thank you for using Book Management System!")
            print("Your library data has been saved. Goodbye!")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1-8.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
