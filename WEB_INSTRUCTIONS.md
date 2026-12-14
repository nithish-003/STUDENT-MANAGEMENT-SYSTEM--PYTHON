# Web Version Instructions

## Quick Start

### 1. Install Flask (if not already installed)

```bash
pip install Flask
```

### 2. Run the Web Application

```bash
python web_app.py
```

### 3. Open in Browser

Navigate to: **http://localhost:5000**

## What You'll See

✅ **Dashboard** - Statistics and recent students  
✅ **Add Student** - Add new student records  
✅ **View Students** - Browse all students in table  
✅ **Search** - Find students by ID, name, branch, or course  
✅ **Export CSV** - Download student data  
✅ **Settings** - System information

## Features

- 📱 Full web browser interface
- 🎨 Professional dark theme with blue accents
- 📊 Live statistics dashboard
- 📋 Responsive table design
- 🔍 Advanced search functionality
- 💾 CSV export capability
- ⚙️ System settings page

## File Structure

```
project/
├── web_app.py           # Flask application
├── templates/           # HTML templates
│   ├── base.html       # Base template with navigation
│   ├── dashboard.html  # Dashboard page
│   ├── add_student.html
│   ├── view_students.html
│   ├── search_student.html
│   ├── update_student.html
│   ├── settings.html
│   └── error.html
├── static/
│   └── style.css       # Professional styling
├── config.py           # Configuration
├── database.py         # Database operations
└── students.db         # SQLite database
```

## Browser Compatibility

✅ Chrome  
✅ Firefox  
✅ Edge  
✅ Safari

## Stop the Server

Press `Ctrl+C` in the terminal to stop the Flask development server.

## Notes

- The web version uses the same SQLite database as the desktop version
- Changes made in web version are reflected in desktop version (and vice versa)
- Default runs on `localhost:5000` (local machine only)
- For production use, configure a proper WSGI server like Gunicorn

Enjoy! 🎉
