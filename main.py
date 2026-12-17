import requests
import sqlite3
import sys
import os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
API_URL = "https://openlibrary.org/search.json"
DB_NAME = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
    "books.db"
)
def fetch_books():
    """Fetch book information from Open Library API."""
    params = {
        "q": "subject:science_fiction",
        "fields": "key,title,author_name,first_publish_year",
        "limit": 10
    }
    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=15,
            headers={
                "User-Agent": "AccuKnoxStudentAssignment/1.0"
            }
        )
        response.raise_for_status()
        data = response.json()
        books = []
        for item in data.get("docs", []):
            work_key = item.get("key")
            if not work_key:
                continue
            authors = item.get("author_name") or []
            books.append({
                "work_key": work_key,
                "title": item.get("title") or "Unknown",
                "author": ", ".join(authors) or "Unknown",
                "publication_year": item.get("first_publish_year")
            })
        print(f"Fetched {len(books)} books successfully.")
        return books
    except requests.exceptions.RequestException as error:
        print("API connection error:", error)
        return []
    except ValueError as error:
        print("JSON processing error:", error)
        return []
def create_database():
    """Create SQLite database and books table."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                work_key TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            )
        """)
    print("Database created successfully.")
def store_books(books):
    """Store book records in SQLite."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.executemany("""
            INSERT INTO books
            (work_key, title, author, publication_year)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(work_key) DO UPDATE SET
                title = excluded.title,
                author = excluded.author,
                publication_year = excluded.publication_year
        """, [
            (
                book["work_key"],
                book["title"],
                book["author"],
                book["publication_year"]
            )
            for book in books
        ])
    print("Book records saved successfully.")
def display_books():
    """Display records stored in SQLite."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT title, author, publication_year
            FROM books
            ORDER BY title
        """)
        records = cursor.fetchall()
    print("\n========== BOOK DETAILS ==========")
    for title, author, year in records:
        print("Title:", title)
        print("Author:", author)
        print("Publication Year:", year or "Not available")
        print("---------------------------------")
def main():
    create_database()
    books = fetch_books()
    if books:
        store_books(books)
    display_books()
if __name__ == "__main__":
    main()
