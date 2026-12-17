import csv
import sqlite3
import os
import re
# Get the current project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "users.csv")
DB_FILE = os.path.join(BASE_DIR, "users.db")
def import_users():
    connection = None
    try:
        # Check whether CSV file exists
        if not os.path.exists(CSV_FILE):
            raise FileNotFoundError("users.csv file not found.")
        # Connect to SQLite database
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                city TEXT NOT NULL
            )
        """)
        imported = 0
        skipped = 0
        # Read CSV data
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            required_columns = {"id", "name", "email", "city"}
            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise ValueError("CSV must contain id, name, email and city columns.")
            for row in reader:
                try:
                    user_id = int(row["id"])
                    name = row["name"].strip()
                    email = row["email"].strip().lower()
                    city = row["city"].strip()
                    if not name or not city:
                        raise ValueError("Name or city is empty.")
                    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                        raise ValueError("Invalid email address.")
                    cursor.execute("""
                        INSERT INTO users (id, name, email, city)
                        VALUES (?, ?, ?, ?)
                    """, (user_id, name, email, city))
                    imported += 1
                except (ValueError, sqlite3.IntegrityError) as error:
                    print(f"Skipped row {reader.line_num}: {error}")
                    skipped += 1
        # Save database changes
        connection.commit()
        print("\nCSV IMPORT COMPLETED")
        print("--------------------")
        print("Records imported:", imported)
        print("Records skipped:", skipped)
        # Display stored records
        cursor.execute("SELECT id, name, email, city FROM users ORDER BY id")
        records = cursor.fetchall()
        print("\nUSER RECORDS IN SQLITE DATABASE")
        print("--------------------------------")
        for record in records:
            print(record)
        print("\nDatabase saved at:", DB_FILE)
    except (FileNotFoundError, ValueError, sqlite3.Error) as error:
        if connection:
            connection.rollback()
        print("Error:", error)
    finally:
        if connection:
            connection.close()
if __name__ == "__main__":
    import_users()
