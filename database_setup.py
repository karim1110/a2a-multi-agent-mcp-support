import sqlite3
import datetime

def create_database():
    conn = sqlite3.connect('customer_service.db')
    cursor = conn.cursor()

    # Create Customers Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT,
        phone TEXT,
        status TEXT CHECK(status IN ('active', 'disabled')),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    # Create Tickets Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        issue TEXT NOT NULL,
        status TEXT CHECK(status IN ('open', 'in_progress', 'resolved')),
        priority TEXT CHECK(priority IN ('low', 'medium', 'high')),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (customer_id) REFERENCES customers (id)
    )
    ''')

    # Insert Test Data
    customers = [
        ('Alice Smith', 'alice@example.com', '555-0101', 'active'),
        ('Bob Jones', 'bob@example.com', '555-0102', 'active'),
        ('Charlie Brown', 'charlie@example.com', '555-0103', 'disabled'),
        ('Diana Prince', 'diana@example.com', '555-0104', 'active'),
        ('Evan Wright', 'evan@example.com', '555-0105', 'active')
    ]

    cursor.executemany('''
    INSERT INTO customers (name, email, phone, status) VALUES (?, ?, ?, ?)
    ''', customers)

    tickets = [
        (1, 'Cannot login to account', 'open', 'high'),
        (1, 'Billing inquiry', 'resolved', 'medium'),
        (2, 'Feature request: Dark mode', 'open', 'low'),
        (4, 'Payment failed', 'in_progress', 'high'),
        (5, 'Update profile picture', 'resolved', 'low')
    ]

    cursor.executemany('''
    INSERT INTO tickets (customer_id, issue, status, priority) VALUES (?, ?, ?, ?)
    ''', tickets)

    conn.commit()
    conn.close()
    print("Database created and initialized with test data.")

if __name__ == '__main__':
    create_database()
