#!/usr/bin/env python3
"""
Student Management System - CLI Version (Legacy)

This is the basic command-line version for reference.
Use main.py for the professional GUI version.
"""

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


def add_student(conn):
    """Add a new student to the database."""
    print("\n--- Add New Student ---")
    student_id = input("Student ID: ").strip()
    full_name = input("Full Name: ").strip()
    age = input("Age: ").strip()
    gender = input("Gender: ").strip()
    branch = input("Branch: ").strip()
    course = input("Course: ").strip()
    phone = input("Phone Number: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()
    marks = input("Marks (optional): ").strip()

    if not student_id or not full_name:
        print("Student ID and Full Name are required.")
        return

    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO students (student_id, full_name, age, gender, branch, course, phone, email, address, marks)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (student_id, full_name, age or None, gender, branch, course, phone, email, address, marks or None),
        )
        conn.commit()
        print("Student record added successfully.")
    except Exception as ex:
        print(f"Error adding student: {ex}")


def view_students(conn):
    """Display all students from the database."""
    print("\n--- View All Students ---")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY full_name")
    rows = cursor.fetchall()
    if not rows:
        print("No records found.")
        return

    for row in rows:
        print_student_row(row)


def search_student(conn):
    """Search for students by ID, name, branch, or course."""
    print("\n--- Search Student ---")
    query = input("Enter Student ID, Name, Branch, or Course: ").strip()
    if not query:
        print("Search query cannot be empty.")
        return

    cursor = conn.cursor()
    search_sql = (
        "SELECT * FROM students WHERE student_id LIKE ? OR full_name LIKE ? OR branch LIKE ? OR course LIKE ?"
    )
    pattern = f"%{query}%"
    cursor.execute(search_sql, (pattern, pattern, pattern, pattern))
    rows = cursor.fetchall()
    if not rows:
        print("No matching student records found.")
        return

    for row in rows:
        print_student_row(row)


def update_student(conn):
    """Update existing student information."""
    print("\n--- Update Student Record ---")
    student_id = input("Enter Student ID to update: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    row = cursor.fetchone()
    if not row:
        print("Student record not found.")
        return

    print("Enter new values or press Enter to keep existing values.")
    full_name = input(f"Full Name [{row['full_name']}]: ").strip() or row['full_name']
    age = input(f"Age [{row['age']}]: ").strip() or row['age']
    gender = input(f"Gender [{row['gender']}]: ").strip() or row['gender']
    branch = input(f"Branch [{row['branch']}]: ").strip() or row['branch']
    course = input(f"Course [{row['course']}]: ").strip() or row['course']
    phone = input(f"Phone Number [{row['phone']}]: ").strip() or row['phone']
    email = input(f"Email [{row['email']}]: ").strip() or row['email']
    address = input(f"Address [{row['address']}]: ").strip() or row['address']
    marks = input(f"Marks [{row['marks']}]: ").strip() or row['marks']

    cursor.execute(
        """
        UPDATE students
        SET full_name = ?, age = ?, gender = ?, branch = ?, course = ?, phone = ?, email = ?, address = ?, marks = ?
        WHERE student_id = ?
        """,
        (full_name, age, gender, branch, course, phone, email, address, marks, student_id),
    )
    conn.commit()
    print("Student record updated successfully.")


def delete_student(conn):
    """Delete a student record from the database."""
    print("\n--- Delete Student Record ---")
    student_id = input("Enter Student ID to delete: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    cursor = conn.cursor()
    cursor.execute("SELECT full_name FROM students WHERE student_id = ?", (student_id,))
    row = cursor.fetchone()
    if not row:
        print("Student record not found.")
        return

    confirm = input(f"Delete record for {row['full_name']}? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Deletion cancelled.")
        return

    cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
    conn.commit()
    print("Student record deleted.")


def print_student_row(row):
    """Print a single student record."""
    print("------------------------------")
    print(f"Student ID: {row['student_id']}")
    print(f"Name: {row['full_name']}")
    print(f"Age: {row['age']}")
    print(f"Gender: {row['gender']}")
    print(f"Branch: {row['branch']}")
    print(f"Course: {row['course']}")
    print(f"Phone: {row['phone']}")
    print(f"Email: {row['email']}")
    print(f"Address: {row['address']}")
    print(f"Marks: {row['marks']}")


def main():
    """Main CLI application loop."""
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    initialize_table(conn)

    actions = {
        '1': add_student,
        '2': view_students,
        '3': search_student,
        '4': update_student,
        '5': delete_student,
        '6': lambda c: sys.exit(0),
    }

    while True:
        print("\n====== Student Management System (CLI) ======")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()
        action = actions.get(choice)
        if action:
            action(conn)
        else:
            print("Invalid option. Choose 1-6.")


if __name__ == '__main__':
    main()
