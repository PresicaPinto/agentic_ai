"""
Storage module - Handles JSON persistence for books.
"""

import json
from pathlib import Path


class Storage:
    def __init__(self, filepath):
        self.filepath = Path(filepath)

    def load_books(self):
        """Load books from JSON file."""
        if not self.filepath.exists():
            return []

        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {self.filepath}")
            return []
        except Exception as e:
            print(f"Error loading books: {e}")
            return []

    def save_books(self, books_data):
        """Save books to JSON file."""
        try:
            self.filepath.parent.mkdir(parents=True, exist_ok=True)
            with open(self.filepath, 'w', encoding='utf-8') as file:
                json.dump(books_data, file, indent=2)
            return True
        except Exception as e:
            print(f"Error saving books: {e}")
            return False
