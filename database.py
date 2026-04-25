import os
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Database:
    def __init__(self):
        self.conn = None
        try:
            self.conn = psycopg2.connect(
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT")
            )
            self.conn.autocommit = True
            print("Successfully connected to the database.")
            self.create_table()
        except Exception as e:
            print(f"Error connecting to database: {e}")

    def create_table(self):
        """Creates the bottles table if it doesn't exist."""
        query = """
        CREATE TABLE IF NOT EXISTS bottles (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            brand VARCHAR(100),
            capacity_ml INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        with self.conn.cursor() as cur:
            cur.execute(query)

    def add_bottle(self, name, brand, capacity_ml):
        """Create: Adds a new bottle record."""
        query = "INSERT INTO bottles (name, brand, capacity_ml) VALUES (%s, %s, %s) RETURNING id;"
        with self.conn.cursor() as cur:
            cur.execute(query, (name, brand, capacity_ml))
            return cur.fetchone()[0]

    def get_all_bottles(self):
        """Read: Returns all bottle records."""
        query = "SELECT id, name, brand, capacity_ml, created_at FROM bottles ORDER BY id;"
        with self.conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()

    def get_bottle_by_id(self, bottle_id):
        """Read: Returns a single bottle record by ID."""
        query = "SELECT id, name, brand, capacity_ml, created_at FROM bottles WHERE id = %s;"
        with self.conn.cursor() as cur:
            cur.execute(query, (bottle_id,))
            return cur.fetchone()

    def update_bottle(self, bottle_id, name=None, brand=None, capacity_ml=None):
        """Update: Updates an existing bottle record."""
        updates = []
        params = []
        if name:
            updates.append("name = %s")
            params.append(name)
        if brand:
            updates.append("brand = %s")
            params.append(brand)
        if capacity_ml:
            updates.append("capacity_ml = %s")
            params.append(capacity_ml)
        
        if not updates:
            return False
        
        params.append(bottle_id)
        query = f"UPDATE bottles SET {', '.join(updates)} WHERE id = %s;"
        with self.conn.cursor() as cur:
            cur.execute(query, tuple(params))
            return cur.rowcount > 0

    def delete_bottle(self, bottle_id):
        """Delete: Removes a bottle record."""
        query = "DELETE FROM bottles WHERE id = %s;"
        with self.conn.cursor() as cur:
            cur.execute(query, (bottle_id,))
            return cur.rowcount > 0

    def __del__(self):
        if self.conn:
            self.conn.close()
