#!/usr/bin/env python3
"""
Student Management System - Professional Edition
Main Application Entry Point

This is an enterprise-grade student management application built with Tkinter
using SQLite or MySQL as the backend database.

Features:
- Professional Dashboard with Statistics
- Sidebar Navigation
- Advanced Student Management
- Data Import/Export
- Modern UI Design
"""

import tkinter as tk
from tkinter import messagebox
import sys
from config import DB_NAME, DB_TYPE, MYSQL_CONFIG
from database import create_sqlite_connection, create_mysql_connection, initialize_table
from professional_ui import ProfessionalStudentManagementApp


def main():
    """Initialize and run the professional application."""
    try:
        # Create database connection
        if DB_TYPE == 'sqlite':
            conn = create_sqlite_connection(DB_NAME)
        elif DB_TYPE == 'mysql':
            conn = create_mysql_connection(**MYSQL_CONFIG)
        else:
            raise ValueError(f"Unknown database type: {DB_TYPE}")
        
        # Initialize database table
        initialize_table(conn)
        
        # Create and run the professional GUI application
        root = tk.Tk()
        app = ProfessionalStudentManagementApp(root, conn)
        root.mainloop()
        
        # Close database connection when app exits
        conn.close()
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to start application:\n{str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
