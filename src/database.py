
import sqlite3
import os
import time

# Path to the database file
DB_FILE = "issues.db"

def get_db():
    """Get a database connection."""
    db = sqlite3.connect(DB_FILE)
    db.row_factory = sqlite3.Row
    return db

def create_tables():
    """Create the database tables if they don't exist."""
    if not os.path.exists(DB_FILE):
        print("Creating database and tables...")
        db = get_db()
        cursor = db.cursor()
        
        # Create issues table
        cursor.execute("""
            CREATE TABLE issues (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                status TEXT NOT NULL,
                priority TEXT NOT NULL,
                assignee TEXT,
                createdAt INTEGER NOT NULL,
                updatedAt INTEGER NOT NULL
            );
        """)

        # Insert sample data
        current_time = int(time.time())
        sample_issues = [
            ('Login button not working', 'open', 'high', 'Alice', current_time, current_time),
            ('User profile page is slow', 'in_progress', 'medium', 'Bob', current_time, current_time),
            ('Incorrect currency symbol on pricing page', 'open', 'medium', 'Charlie', current_time, current_time),
            ('API documentation needs updating', 'closed', 'low', 'Alice', current_time, current_time),
            ('Add dark mode feature', 'open', 'low', 'Unassigned', current_time, current_time),
            ('Fix typo in footer', 'closed', 'low', 'David', current_time, current_time),
            ('Search functionality is case-sensitive', 'in_progress', 'medium', 'Bob', current_time, current_time),
            ('Pagination not working on mobile', 'open', 'high', 'Eve', current_time, current_time),
            ('Export to CSV feature throws error', 'open', 'high', 'Charlie', current_time, current_time),
            ('Update terms and conditions', 'open', 'low', 'Unassigned', current_time, current_time),
            ('Dashboard widgets fail to load', 'in_progress', 'high', 'Alice', current_time, current_time),
            ('Improve accessibility for screen readers', 'open', 'medium', 'Frank', current_time, current_time)
        ]
        
        cursor.executemany("""
            INSERT INTO issues (title, status, priority, assignee, createdAt, updatedAt)
            VALUES (?, ?, ?, ?, ?, ?)
        """, sample_issues)

        db.commit()
        db.close()
        print("Database created successfully.")
