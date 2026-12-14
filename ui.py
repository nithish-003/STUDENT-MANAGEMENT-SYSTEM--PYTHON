import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from config import COLORS, FONTS, PADDING, WINDOW_WIDTH, WINDOW_HEIGHT, ENTRY_WIDTH, BUTTON_WIDTH
import database


class StudentManagementApp:
    def __init__(self, root, conn):
        self.root = root
        self.conn = conn
        self.root.title("Student Management System")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        
        # Set style
        self.setup_styles()
        
        # Create main frame
        self.create_main_frame()

    def setup_styles(self):
        """Configure ttk styles."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure button style
        style.configure('Primary.TButton',
                       background=COLORS['secondary'],
                       foreground=COLORS['white'],
                       borderwidth=0,
                       focuscolor='none',
                       padding=10)
        
        style.configure('Danger.TButton',
                       background=COLORS['danger'],
                       foreground=COLORS['white'],
                       borderwidth=0,
                       focuscolor='none',
                       padding=10)
        
        style.configure('Success.TButton',
                       background=COLORS['success'],
                       foreground=COLORS['white'],
                       borderwidth=0,
                       focuscolor='none',
                       padding=10)

    def create_main_frame(self):
        """Create the main application frame."""
        # Header
        self.create_header()
        
        # Main content area
        self.main_content = tk.Frame(self.root, bg=COLORS['light'])
        self.main_content.pack(fill=tk.BOTH, expand=True, padx=PADDING, pady=PADDING)
        
        # Show menu by default
        self.show_menu()

    def create_header(self):
        """Create the header section."""
        header = tk.Frame(self.root, bg=COLORS['primary'], height=60)
        header.pack(fill=tk.X)
        
        title_label = tk.Label(header, text="Student Management System", 
                               font=FONTS['title'], bg=COLORS['primary'], 
                               fg=COLORS['white'])
        title_label.pack(pady=10)

    def clear_main_content(self):
        """Clear the main content area."""
        for widget in self.main_content.winfo_children():
            widget.destroy()

    def show_menu(self):
        """Show main menu."""
        self.clear_main_content()
        
        frame = tk.Frame(self.main_content, bg=COLORS['light'])
        frame.pack(expand=True)
        
        title = tk.Label(frame, text="Main Menu", font=FONTS['heading'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(pady=20)
        
        buttons = [
            ("Add Student", self.show_add_student),
            ("View All Students", self.show_view_students),
            ("Search Student", self.show_search_student),
            ("Update Student", self.show_update_student),
            ("Delete Student", self.show_delete_student),
        ]
        
        for text, command in buttons:
            btn = tk.Button(frame, text=text, command=command, 
                           bg=COLORS['secondary'], fg=COLORS['white'],
                           font=FONTS['button'], width=BUTTON_WIDTH,
                           padx=20, pady=10, relief=tk.FLAT,
                           activebackground=COLORS['primary'])
            btn.pack(pady=10)
        
        exit_btn = tk.Button(frame, text="Exit", command=self.root.quit,
                            bg=COLORS['danger'], fg=COLORS['white'],
                            font=FONTS['button'], width=BUTTON_WIDTH,
                            padx=20, pady=10, relief=tk.FLAT,
                            activebackground=COLORS['primary'])
        exit_btn.pack(pady=10)

    def show_add_student(self):
        """Show add student form."""
        self.clear_main_content()
        
        frame = tk.Frame(self.main_content, bg=COLORS['light'])
        frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(frame, text="Add New Student", font=FONTS['heading'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(pady=10)
        
        form_frame = tk.Frame(frame, bg=COLORS['light'])
        form_frame.pack(padx=20, pady=20)
        
        fields = [
            ("Student ID", "student_id"),
            ("Full Name", "full_name"),
            ("Age", "age"),
            ("Gender", "gender"),
            ("Branch", "branch"),
            ("Course", "course"),
            ("Phone Number", "phone"),
            ("Email", "email"),
            ("Address", "address"),
            ("Marks", "marks"),
        ]
        
        entries = {}
        for label_text, field_name in fields:
            label = tk.Label(form_frame, text=label_text + ":", font=FONTS['normal'],
                            bg=COLORS['light'], fg=COLORS['text'])
            label.pack(anchor=tk.W, pady=5)
            
            entry = tk.Entry(form_frame, width=ENTRY_WIDTH, font=FONTS['normal'],
                            relief=tk.FLAT, bg=COLORS['white'], fg=COLORS['text'],
                            bd=1)
            entry.pack(fill=tk.X, pady=5)
            entries[field_name] = entry
        
        def save_student():
            try:
                data = {k: v.get() if k in ['student_id', 'full_name', 'gender', 'branch', 'course', 'phone', 'email', 'address'] 
                        else (int(v.get()) if v.get() and k == 'age' else (float(v.get()) if v.get() and k == 'marks' else None))
                        for k, v in entries.items()}
                
                if database.add_student(self.conn, **data):
                    messagebox.showinfo("Success", "Student added successfully!")
                    self.show_menu()
                else:
                    messagebox.showerror("Error", "Failed to add student. Please check the data.")
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {str(e)}")
        
        button_frame = tk.Frame(frame, bg=COLORS['light'])
        button_frame.pack(pady=20)
        
        save_btn = tk.Button(button_frame, text="Save", command=save_student,
                            bg=COLORS['success'], fg=COLORS['white'],
                            font=FONTS['button'], width=BUTTON_WIDTH,
                            padx=20, pady=10, relief=tk.FLAT,
                            activebackground=COLORS['primary'])
        save_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = tk.Button(button_frame, text="Cancel", command=self.show_menu,
                              bg=COLORS['danger'], fg=COLORS['white'],
                              font=FONTS['button'], width=BUTTON_WIDTH,
                              padx=20, pady=10, relief=tk.FLAT,
                              activebackground=COLORS['primary'])
        cancel_btn.pack(side=tk.LEFT, padx=5)

    def show_view_students(self):
        """Show all students."""
        self.clear_main_content()
        
        frame = tk.Frame(self.main_content, bg=COLORS['light'])
        frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(frame, text="All Students", font=FONTS['heading'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(pady=10)
        
        students = database.get_all_students(self.conn)
        
        if not students:
            msg = tk.Label(frame, text="No students found.", font=FONTS['normal'],
                          bg=COLORS['light'], fg=COLORS['text'])
            msg.pack(pady=20)
        else:
            # Create treeview
            columns = ('ID', 'Name', 'Age', 'Gender', 'Branch', 'Course', 'Phone', 'Email')
            tree = ttk.Treeview(frame, columns=columns, height=15, show='headings')
            tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=100)
            
            for student in students:
                tree.insert('', tk.END, values=(
                    student['student_id'], student['full_name'], student['age'],
                    student['gender'], student['branch'], student['course'],
                    student['phone'], student['email']
                ))
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            tree.configure(yscroll=scrollbar.set)
        
        back_btn = tk.Button(frame, text="Back to Menu", command=self.show_menu,
                            bg=COLORS['secondary'], fg=COLORS['white'],
                            font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                            activebackground=COLORS['primary'])
        back_btn.pack(pady=10)

    def show_search_student(self):
        """Show search student form."""
        self.clear_main_content()
        
        frame = tk.Frame(self.main_content, bg=COLORS['light'])
        frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(frame, text="Search Student", font=FONTS['heading'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(pady=10)
        
        search_frame = tk.Frame(frame, bg=COLORS['light'])
        search_frame.pack(padx=20, pady=10)
        
        label = tk.Label(search_frame, text="Search by ID, Name, Branch, or Course:",
                        font=FONTS['normal'], bg=COLORS['light'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=5)
        
        search_entry = tk.Entry(search_frame, width=ENTRY_WIDTH, font=FONTS['normal'],
                               relief=tk.FLAT, bg=COLORS['white'], fg=COLORS['text'])
        search_entry.pack(fill=tk.X, pady=5)
        
        result_frame = tk.Frame(frame, bg=COLORS['light'])
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        def do_search():
            result_frame.destroy()
            query = search_entry.get()
            if not query:
                messagebox.showwarning("Warning", "Please enter a search query.")
                return
            
            results = database.search_students(self.conn, query)
            
            new_result_frame = tk.Frame(frame, bg=COLORS['light'])
            new_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
            
            if not results:
                msg = tk.Label(new_result_frame, text="No students found.",
                              font=FONTS['normal'], bg=COLORS['light'], fg=COLORS['text'])
                msg.pack(pady=20)
            else:
                for student in results:
                    info_text = f"ID: {student['student_id']} | Name: {student['full_name']} | Age: {student['age']} | "
                    info_text += f"Gender: {student['gender']} | Branch: {student['branch']} | Course: {student['course']}"
                    
                    info_label = tk.Label(new_result_frame, text=info_text, font=FONTS['small'],
                                         bg=COLORS['white'], fg=COLORS['text'],
                                         justify=tk.LEFT, padx=10, pady=5, relief=tk.FLAT)
                    info_label.pack(fill=tk.X, pady=5)
        
        search_btn = tk.Button(search_frame, text="Search", command=do_search,
                              bg=COLORS['success'], fg=COLORS['white'],
                              font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                              activebackground=COLORS['primary'])
        search_btn.pack(pady=5)
        
        back_btn = tk.Button(frame, text="Back to Menu", command=self.show_menu,
                            bg=COLORS['secondary'], fg=COLORS['white'],
                            font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                            activebackground=COLORS['primary'])
        back_btn.pack(pady=10)

    def show_update_student(self):
        """Show update student form."""
        self.clear_main_content()
        
        frame = tk.Frame(self.main_content, bg=COLORS['light'])
        frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(frame, text="Update Student", font=FONTS['heading'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(pady=10)
        
        search_frame = tk.Frame(frame, bg=COLORS['light'])
        search_frame.pack(padx=20, pady=10)
        
        label = tk.Label(search_frame, text="Student ID:", font=FONTS['normal'],
                        bg=COLORS['light'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=5)
        
        id_entry = tk.Entry(search_frame, width=ENTRY_WIDTH, font=FONTS['normal'],
                           relief=tk.FLAT, bg=COLORS['white'], fg=COLORS['text'])
        id_entry.pack(fill=tk.X, pady=5)
        
        form_frame = tk.Frame(frame, bg=COLORS['light'])
        form_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        def load_student():
            student_id = id_entry.get()
            if not student_id:
                messagebox.showwarning("Warning", "Please enter a Student ID.")
                return
            
            student = database.get_student_by_id(self.conn, student_id)
            if not student:
                messagebox.showerror("Error", "Student not found.")
                return
            
            # Clear form
            for widget in form_frame.winfo_children():
                widget.destroy()
            
            # Populate form with student data
            fields = [
                ("Full Name", "full_name", student['full_name']),
                ("Age", "age", student['age']),
                ("Gender", "gender", student['gender']),
                ("Branch", "branch", student['branch']),
                ("Course", "course", student['course']),
                ("Phone Number", "phone", student['phone']),
                ("Email", "email", student['email']),
                ("Address", "address", student['address']),
                ("Marks", "marks", student['marks']),
            ]
            
            entries = {}
            for label_text, field_name, value in fields:
                label = tk.Label(form_frame, text=label_text + ":", font=FONTS['normal'],
                                bg=COLORS['light'], fg=COLORS['text'])
                label.pack(anchor=tk.W, pady=5)
                
                entry = tk.Entry(form_frame, width=ENTRY_WIDTH, font=FONTS['normal'],
                               relief=tk.FLAT, bg=COLORS['white'], fg=COLORS['text'])
                entry.insert(0, str(value) if value else "")
                entry.pack(fill=tk.X, pady=5)
                entries[field_name] = entry
            
            def save_changes():
                try:
                    data = {
                        'full_name': entries['full_name'].get(),
                        'age': int(entries['age'].get()) if entries['age'].get() else None,
                        'gender': entries['gender'].get(),
                        'branch': entries['branch'].get(),
                        'course': entries['course'].get(),
                        'phone': entries['phone'].get(),
                        'email': entries['email'].get(),
                        'address': entries['address'].get(),
                        'marks': float(entries['marks'].get()) if entries['marks'].get() else None,
                    }
                    
                    if database.update_student(self.conn, student_id, **data):
                        messagebox.showinfo("Success", "Student updated successfully!")
                        self.show_menu()
                    else:
                        messagebox.showerror("Error", "Failed to update student.")
                except ValueError as e:
                    messagebox.showerror("Error", f"Invalid input: {str(e)}")
            
            button_frame = tk.Frame(form_frame, bg=COLORS['light'])
            button_frame.pack(pady=20)
            
            save_btn = tk.Button(button_frame, text="Save Changes", command=save_changes,
                                bg=COLORS['success'], fg=COLORS['white'],
                                font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                                activebackground=COLORS['primary'])
            save_btn.pack(side=tk.LEFT, padx=5)
            
            cancel_btn = tk.Button(button_frame, text="Cancel", command=self.show_menu,
                                  bg=COLORS['danger'], fg=COLORS['white'],
                                  font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                                  activebackground=COLORS['primary'])
            cancel_btn.pack(side=tk.LEFT, padx=5)
        
        load_btn = tk.Button(search_frame, text="Load Student", command=load_student,
                            bg=COLORS['secondary'], fg=COLORS['white'],
                            font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                            activebackground=COLORS['primary'])
        load_btn.pack(pady=5)
        
        back_btn = tk.Button(frame, text="Back to Menu", command=self.show_menu,
                            bg=COLORS['secondary'], fg=COLORS['white'],
                            font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                            activebackground=COLORS['primary'])
        back_btn.pack(side=tk.BOTTOM, pady=10)

    def show_delete_student(self):
        """Show delete student dialog."""
        self.clear_main_content()
        
        frame = tk.Frame(self.main_content, bg=COLORS['light'])
        frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(frame, text="Delete Student", font=FONTS['heading'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(pady=10)
        
        form_frame = tk.Frame(frame, bg=COLORS['light'])
        form_frame.pack(padx=20, pady=20)
        
        label = tk.Label(form_frame, text="Student ID:", font=FONTS['normal'],
                        bg=COLORS['light'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=5)
        
        id_entry = tk.Entry(form_frame, width=ENTRY_WIDTH, font=FONTS['normal'],
                           relief=tk.FLAT, bg=COLORS['white'], fg=COLORS['text'])
        id_entry.pack(fill=tk.X, pady=5)
        
        def delete():
            student_id = id_entry.get()
            if not student_id:
                messagebox.showwarning("Warning", "Please enter a Student ID.")
                return
            
            student = database.get_student_by_id(self.conn, student_id)
            if not student:
                messagebox.showerror("Error", "Student not found.")
                return
            
            confirm = messagebox.askyesno("Confirm", 
                                         f"Are you sure you want to delete {student['full_name']}?")
            if confirm:
                if database.delete_student(self.conn, student_id):
                    messagebox.showinfo("Success", "Student deleted successfully!")
                    self.show_menu()
                else:
                    messagebox.showerror("Error", "Failed to delete student.")
        
        button_frame = tk.Frame(frame, bg=COLORS['light'])
        button_frame.pack(pady=20)
        
        delete_btn = tk.Button(button_frame, text="Delete", command=delete,
                              bg=COLORS['danger'], fg=COLORS['white'],
                              font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                              activebackground=COLORS['primary'])
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = tk.Button(button_frame, text="Cancel", command=self.show_menu,
                              bg=COLORS['secondary'], fg=COLORS['white'],
                              font=FONTS['button'], padx=20, pady=10, relief=tk.FLAT,
                              activebackground=COLORS['primary'])
        cancel_btn.pack(side=tk.LEFT, padx=5)
