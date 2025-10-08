import sqlite3

conn = sqlite3.connect('us_macro_2020_2025.db')
cursor = conn.cursor()

# Get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [row[0] for row in cursor.fetchall()]
print("Tables:", tables)

# Display the first few rows of each table
for table in tables:
    print(f"\n--- {table} ---")
    try:
        cursor.execute(f"SELECT * FROM {table} LIMIT 5;")
        rows = cursor.fetchall()
        if not rows:
            print("(Table is empty)")
        else:
            for row in rows:
                print(row)
    except Exception as e:
        print(f"Failed to read table {table}: {e}")

conn.close()