import sqlite3
from sqlite3 import Connection
import sys

try:
    import mysql.connector
except ImportError:
    mysql = None


def create_sqlite_connection(db_file: str) -> Connection:
    """Create SQLite database connection."""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    return conn


def create_mysql_connection(host: str, user: str, password: str, database: str):
    """Create MySQL database connection."""
    if mysql is None:
        raise RuntimeError("mysql-connector-python is not installed. Install with: pip install mysql-connector-python")
    return mysql.connector.connect(host=host, user=user, password=password, database=database)


def initialize_table(conn):
    """Create students table if it doesn't exist."""
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            full_name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            branch TEXT,
            course TEXT,
            phone TEXT,
            email TEXT,
            address TEXT,
            marks REAL
        )
        """
    )
    conn.commit()


def add_student(conn, student_id: str, full_name: str, age: int = None, gender: str = None,
                branch: str = None, course: str = None, phone: str = None, email: str = None,
                address: str = None, marks: float = None) -> bool:
    """Add a new student to the database."""
    if not student_id or not full_name:
        return False

    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO students (student_id, full_name, age, gender, branch, course, phone, email, address, marks)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (student_id, full_name, age, gender, branch, course, phone, email, address, marks),
        )
        conn.commit()
        return True
    except Exception as ex:
        print(f"Error adding student: {ex}")
        return False


def get_all_students(conn) -> list:
    """Retrieve all students from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY full_name")
    return cursor.fetchall()


def search_students(conn, query: str) -> list:
    """Search for students by ID, name, branch, or course."""
    cursor = conn.cursor()
    pattern = f"%{query}%"
    cursor.execute(
        "SELECT * FROM students WHERE student_id LIKE ? OR full_name LIKE ? OR branch LIKE ? OR course LIKE ?",
        (pattern, pattern, pattern, pattern)
    )
    return cursor.fetchall()


def get_student_by_id(conn, student_id: str):
    """Get a specific student by ID."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    return cursor.fetchone()


def update_student(conn, student_id: str, full_name: str = None, age: int = None,
                   gender: str = None, branch: str = None, course: str = None,
                   phone: str = None, email: str = None, address: str = None,
                   marks: float = None) -> bool:
    """Update student information."""
    # Get existing record
    existing = get_student_by_id(conn, student_id)
    if not existing:
        return False

    # Use existing values if new ones not provided
    full_name = full_name or existing['full_name']
    age = age if age is not None else existing['age']
    gender = gender or existing['gender']
    branch = branch or existing['branch']
    course = course or existing['course']
    phone = phone or existing['phone']
    email = email or existing['email']
    address = address or existing['address']
    marks = marks if marks is not None else existing['marks']

    cursor = conn.cursor()
    try:
        cursor.execute(
            """UPDATE students
               SET full_name = ?, age = ?, gender = ?, branch = ?, course = ?, phone = ?, email = ?, address = ?, marks = ?
               WHERE student_id = ?""",
            (full_name, age, gender, branch, course, phone, email, address, marks, student_id),
        )
        conn.commit()
        return True
    except Exception as ex:
        print(f"Error updating student: {ex}")
        return False


def delete_student(conn, student_id: str) -> bool:
    """Delete a student record."""
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
        conn.commit()
        return True
    except Exception as ex:
        print(f"Error deleting student: {ex}")
        return False
