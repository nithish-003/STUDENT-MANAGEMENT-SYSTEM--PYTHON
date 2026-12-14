#!/usr/bin/env python3
"""
Student Management System - Web Edition
Flask-based web application with SQLite/MySQL backend
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, g
from database import create_sqlite_connection, create_mysql_connection, initialize_table, add_student, get_all_students, search_students, get_student_by_id, update_student, delete_student
from config import DB_NAME, DB_TYPE, MYSQL_CONFIG
import csv
from io import StringIO
import os

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

def get_db():
    """Get database connection for this request"""
    if 'db' not in g:
        if DB_TYPE == 'sqlite':
            g.db = create_sqlite_connection(DB_NAME)
        else:
            g.db = create_mysql_connection(**MYSQL_CONFIG)
        initialize_table(g.db)
    return g.db

@app.teardown_appcontext
def close_db(error):
    """Close database connection at end of request"""
    db = g.pop('db', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    """Dashboard page"""
    try:
        conn = get_db()
        students = get_all_students(conn)
        total_students = len(students)
        
        # Calculate statistics
        branches = set()
        courses = set()
        if students:
            for student in students:
                if student['branch']:
                    branches.add(student['branch'])
                if student['course']:
                    courses.add(student['course'])
        
        stats = {
            'total': total_students,
            'branches': len(branches),
            'courses': len(courses),
            'last_updated': students[0]['student_id'] if students else 'N/A'
        }
        
        recent = students[:5] if students else []
        
        return render_template('dashboard.html', stats=stats, recent=recent)
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/add', methods=['GET', 'POST'])
def add():
    """Add student page"""
    if request.method == 'POST':
        try:
            conn = get_db()
            data = request.form
            add_student(conn, 
                student_id=data.get('student_id'),
                full_name=data.get('full_name'),
                age=int(data.get('age', 0)) if data.get('age') else None,
                gender=data.get('gender'),
                branch=data.get('branch'),
                course=data.get('course'),
                phone=data.get('phone'),
                email=data.get('email'),
                address=data.get('address'),
                marks=float(data.get('marks', 0)) if data.get('marks') else None
            )
            return redirect(url_for('view'))
        except Exception as e:
            return render_template('add_student.html', error=str(e))
    
    return render_template('add_student.html')

@app.route('/view')
def view():
    """View all students"""
    try:
        conn = get_db()
        students = get_all_students(conn)
        return render_template('view_students.html', students=students)
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/search', methods=['GET', 'POST'])
def search():
    """Search students"""
    results = []
    search_query = ''
    
    if request.method == 'POST':
        search_query = request.form.get('query', '')
        if search_query:
            try:
                conn = get_db()
                results = search_students(conn, search_query)
            except Exception as e:
                return render_template('error.html', error=str(e))
    
    return render_template('search_student.html', results=results, search_query=search_query)

@app.route('/update/<student_id>', methods=['GET', 'POST'])
def update(student_id):
    """Update student"""
    try:
        conn = get_db()
        if request.method == 'POST':
            data = request.form
            update_student(conn,
                student_id=student_id,
                full_name=data.get('full_name'),
                age=int(data.get('age', 0)) if data.get('age') else None,
                gender=data.get('gender'),
                branch=data.get('branch'),
                course=data.get('course'),
                phone=data.get('phone'),
                email=data.get('email'),
                address=data.get('address'),
                marks=float(data.get('marks', 0)) if data.get('marks') else None
            )
            return redirect(url_for('view'))
        
        student = get_student_by_id(conn, student_id)
        if not student:
            return render_template('error.html', error='Student not found')
        
        return render_template('update_student.html', student=student)
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/delete/<student_id>', methods=['POST'])
def delete(student_id):
    """Delete student"""
    try:
        conn = get_db()
        delete_student(conn, student_id)
        return redirect(url_for('view'))
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/export')
def export():
    """Export to CSV"""
    try:
        conn = get_db()
        students = get_all_students(conn)
        output = StringIO()
        writer = csv.writer(output)
        
        # Header
        writer.writerow(['Student ID', 'Full Name', 'Age', 'Gender', 'Branch', 'Course', 'Phone', 'Email', 'Address', 'Marks'])
        
        # Data
        for student in students:
            writer.writerow([
                student['student_id'],
                student['full_name'],
                student['age'],
                student['gender'],
                student['branch'],
                student['course'],
                student['phone'],
                student['email'],
                student['address'],
                student['marks']
            ])
        
        response_text = output.getvalue()
        response = app.response_class(
            response=response_text,
            status=200,
            mimetype='text/csv',
            headers={'Content-Disposition': 'attachment; filename="students.csv"'}
        )
        return response
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/settings')
def settings():
    """Settings page"""
    info = {
        'database': DB_TYPE,
        'database_file': DB_NAME if DB_TYPE == 'sqlite' else MYSQL_CONFIG.get('database'),
        'version': '1.0.0',
        'python_version': '3.7+'
    }
    return render_template('settings.html', info=info)


@app.route('/profile/<student_id>')
def profile(student_id):
    """Render a printable profile document for a student"""
    try:
        conn = get_db()
        student = get_student_by_id(conn, student_id)
        if not student:
            return render_template('error.html', error='Student not found')
        return render_template('profile_document.html', student=student)
    except Exception as e:
        return render_template('error.html', error=str(e))

if __name__ == '__main__':
    print("🚀 Student Management System - Web Edition")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("📊 Dashboard: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    app.run(debug=True, host='localhost', port=5000)
