# CSV to SQLite User Data Import
## Objective
Import user information from a CSV file into an SQLite database using Python.
## Technologies Used
- Python
- CSV module
- SQLite3
## Files
- users.csv: Contains sample user records.
- import_users.py: Reads CSV data and inserts records into SQLite.
- users.db: Stores the imported user information.
## Features
- Reads user records from CSV.
- Validates email addresses.
- Creates an SQLite users table.
- Prevents duplicate IDs and email addresses.
- Displays imported records.
## Execution
Run the following command:
python import_users.py