# 📚 Book Management System

A simple command-line Book Management System built with Python - similar to the movie_agent project. Organize your personal library with ease!

## Features

- ✅ Add new books with title, author, genre, and year
- ✅ List all books in your library
- ✅ Search books by title, author, or genre
- ✅ Delete books from your library
- ✅ View library statistics
- ✅ Persistent storage using JSON
- ✅ Clean CLI interface

## Project Structure

```
book-management-system/
├── main.py              # Main application with CLI interface
├── book.py              # Book class definition
├── storage.py           # JSON storage handling
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── data/
    └── books.json      # Book data storage (auto-created)
```

## Installation

1. **Extract/Clone the project**
   ```bash
   cd /path/to/book-management-system
   ```

2. **Python Requirements**
   - Python 3.7 or higher
   - No external dependencies needed (uses standard library only)

3. **Install dependencies (optional - for development)**
   ```bash
   pip install -r requirements.txt
   ```

## Running in PyCharm

1. **Open Project in PyCharm**
   - Launch PyCharm
   - File → Open → Select `book-management-system` folder
   - Wait for PyCharm to index the project

2. **Configure Python Interpreter**
   - File → Settings → Project → Python Interpreter
   - Select or add Python 3.7+ interpreter

3. **Run the Application**
   - Right-click on `main.py`
   - Select "Run 'main'"
   - OR press `Shift+F10` with `main.py` open
   - OR use the terminal: `python main.py`

4. **Create Run Configuration (Optional)**
   - Run → Edit Configurations
   - Click "+" → Python
   - Name: "BookManager"
   - Script path: `path/to/book-management-system/main.py`
   - Working directory: `path/to/book-management-system`
   - Save and run!

## 🚀 Usage

This application can be run in two ways.  
The recommended method for a guaranteed working experience is to use the `app_combined.py` script.

---

### ✅ Recommended: Running the Combined File

This script bundles all necessary code into a single file to avoid potential environment-specific import issues.

```bash
python app_combined.py
```

Note:
If you encounter an ImportError when running main.py, this is likely due to a local Python path issue.
Please use app_combined.py instead.

```bash
python main.py
```
## Starting the Application
#### Main Menu Options

```
==================================================
       📚 BOOK MANAGEMENT SYSTEM
==================================================
1. Add a new book
2. List all books
3. Search by title
4. Search by author
5. Search by genre
6. Delete a book
7. View statistics
8. Exit
==================================================
```

### Example Usage

1. **Add a Book**
   ```
   Enter book title: The Great Gatsby
   Enter author name: F. Scott Fitzgerald
   Enter genre: Fiction
   Enter publication year: 1925
   ✅ Book added successfully!
   ```

2. **List All Books**
   ```
   📚 Found 1 book(s):
   --------------------------------------------------
   [ID: 1] 'The Great Gatsby' by F. Scott Fitzgerald (1925) - Fiction
   ```

3. **Search Books**
   - Search by title, author, or genre
   - Partial matches supported (e.g., "great" matches "Great Gatsby")

4. **View Statistics**
   ```
   📊 Library Statistics
   --------------------------------------------------
   Total Books: 5
   Books by Genre:
     • Fiction: 3
     • Science: 2
   Books by Author:
     • F. Scott Fitzgerald: 1
     • George Orwell: 2
   ```

## Data Storage

- Books are stored in `data/books.json`
- Automatically created on first run
- Human-readable JSON format
- Can be manually edited if needed

### Sample books.json Format

```json
[
  {
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "genre": "Fiction",
    "year": 1925,
    "book_id": 1
  }
]
```

## Classes

### Book Class (`book.py`)
- Represents a single book
- Attributes: title, author, genre, year, book_id
- Methods: `to_dict()`, `from_dict()`, `__str__()`

### Storage Class (`storage.py`)
- Handles JSON persistence
- Methods: `load_books()`, `save_books()`
- Error handling for file operations

### BookManager Class (`main.py`)
- Main business logic
- Methods:
  - `add_book(title, author, genre, year)`
  - `list_books()`
  - `search_by_title(title)`
  - `search_by_author(author)`
  - `search_by_genre(genre)`
  - `delete_book(book_id)`
  - `get_book_stats()`

## GitHub Setup

### Initialize Git Repository

```bash
cd book-management-system
git init
git add .
git commit -m "Initial commit: Book Management System"
```

### Push to GitHub

```bash
# Create a new repository on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/book-management-system.git
git branch -M main
git push -u origin main
```

## Troubleshooting

### PyCharm Issues

**Problem**: Can't run main.py
- **Solution**: Check Python interpreter is configured correctly

**Problem**: Module not found errors
- **Solution**: Ensure you're running from the project root directory

**Problem**: Working directory issues
- **Solution**: Set working directory to project root in Run Configuration

### Application Issues

**Problem**: books.json not created
- **Solution**: Ensure `data/` directory exists and is writable

**Problem**: Data not saving
- **Solution**: Check file permissions for `data/books.json`

## Future Enhancements

- [ ] Add book ratings and reviews
- [ ] Add "read/unread" status
- [ ] Export library to CSV/PDF
- [ ] Add book cover images
- [ ] Integration with book APIs (Google Books, Open Library)
- [ ] Add tags/categories system
- [ ] Web interface (Flask/Django)
- [ ] Unit tests

## License

MIT License - feel free to use and modify!

## Credits

Inspired by the movie_agent project structure.
