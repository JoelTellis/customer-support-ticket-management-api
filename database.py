
import sqlite3

# Connect to SQLite database
def get_db_connection():
    conn = sqlite3.connect("tickets.db")
    return conn


# Create tickets table
def create_table():

    conn = get_db_connection()

    # Execute SQL query to create table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT UNIQUE,
            customer_name TEXT NOT NULL,
            issue TEXT NOT NULL,
            status TEXT DEFAULT 'Open'
        )
    """)

    # Save changes
    conn.commit()

    # Close database connection
    conn.close()

    print("Tickets table created successfully!")


# Run table creation
create_table()

conn = get_db_connection()
cursor = conn.cursor()

# Display all tables in the database
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")

print(cursor.fetchall())

conn.close()


# Connect to database
conn = get_db_connection()
cursor = conn.cursor()

# Fetch all tickets
cursor.execute("SELECT * FROM tickets")

# Display ticket records
tickets = cursor.fetchall()

print("Tickets stored in database:")
for ticket in tickets:
    print(ticket)

# Close connection
conn.close()



# Test duplicate Ticket ID
conn = get_db_connection()
cursor = conn.cursor()

try:
    cursor.execute("""
        INSERT INTO tickets (ticket_id, customer_name, issue, status)
        VALUES (?, ?, ?, ?)
    """, ("TKT001", "Test User", "Testing duplicate", "Open"))

    conn.commit()
    print("Ticket inserted successfully")

except sqlite3.IntegrityError:
    print("Duplicate Ticket ID rejected!")

finally:
    conn.close()