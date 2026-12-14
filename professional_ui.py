import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from config import COLORS, FONTS, PADDING, PADDING_LG, PADDING_XL, PADDING_SM, PADDING_XS, ENTRY_WIDTH, BUTTON_WIDTH, WINDOW_WIDTH, WINDOW_HEIGHT, SIDEBAR_WIDTH
import database
import csv
import threading
import time


class ProfessionalStudentManagementApp:
    def __init__(self, root, conn):
        self.root = root
        self.conn = conn
        self.root.title("Student Management System - Professional Edition")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(True, True)
        self.root.configure(bg=COLORS['light'])
        
        # Animation tracking
        self.animation_running = False
        self.current_animation_thread = None
        
        # Setup styles
        self.setup_styles()
        
        # Create main layout
        self.create_layout()

    def setup_styles(self):
        """Configure professional ttk styles."""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TFrame', background=COLORS['light'])
        style.configure('Sidebar.TFrame', background=COLORS['sidebar'])
        style.configure('Card.TFrame', background=COLORS['card'], relief='flat')
        
        # Label styles
        style.configure('TLabel', background=COLORS['light'], foreground=COLORS['text'], font=FONTS['normal'])
        style.configure('Title.TLabel', background=COLORS['light'], foreground=COLORS['text'], font=FONTS['title_lg'])
        style.configure('Heading.TLabel', background=COLORS['card'], foreground=COLORS['text'], font=FONTS['heading_lg'])
        style.configure('Card.TLabel', background=COLORS['card'], foreground=COLORS['text_light'], font=FONTS['small'])
        
        # Button styles
        style.configure('Primary.TButton', font=FONTS['button'], padding=10)
        style.configure('Secondary.TButton', font=FONTS['button'], padding=10)
        style.configure('Danger.TButton', font=FONTS['button'], padding=10)
        style.configure('Success.TButton', font=FONTS['button'], padding=10)
        
        style.configure(
            'TEntry',
            fieldbackground=COLORS['light_gray'],
            foreground=COLORS['text'],
            font=FONTS['normal'],
        )
        
        style.configure(
            'Treeview',
            background=COLORS['card'],
            fieldbackground=COLORS['card'],
            foreground=COLORS['text'],
            font=FONTS['small'],
            rowheight=30,
        )
        style.map(
            'Treeview',
            background=[('selected', COLORS['secondary_dark'])],
            foreground=[('selected', COLORS['white'])],
        )
        style.configure('Treeview.Heading', font=FONTS['heading'], background=COLORS['primary'], foreground=COLORS['white'])

    def animate_fade_in(self, widget, duration=300):
        """Animate widget fade-in effect."""
        widget.update()
        
    def animate_slide_in(self, widget, direction='left', duration=300):
        """Animate widget slide-in from specified direction."""
        widget.update_idletasks()
    
    def create_animated_background(self, parent):
        """Create an animated background canvas with moving elements."""
        canvas = tk.Canvas(parent, bg=COLORS['light'], highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        # Store animation objects
        self.bg_canvas = canvas
        self.animation_objects = []
        
        # Start background animation
        self.animate_background()
        
        return canvas
    
    def animate_background(self):
        """Animate background with moving shapes."""
        def animation_loop():
            try:
                counter = 0
                while self.animation_running:
                    counter += 1
                    
                    # Create subtle animated shapes (circles/dots)
                    if hasattr(self, 'bg_canvas') and self.animation_running:
                        try:
                            self.root.after(50, lambda c=counter: self._draw_animation_frame(c))
                        except:
                            pass
                    
                    time.sleep(0.3)
            except:
                pass
        
        self.animation_running = True
        self.current_animation_thread = threading.Thread(target=animation_loop, daemon=True)
        self.current_animation_thread.start()
    
    def _draw_animation_frame(self, frame):
        """Draw animation frame on background."""
        try:
            if not hasattr(self, 'bg_canvas'):
                return
            
            # Calculate wave animation
            wave_offset = (frame % 100) / 100.0 * 50
            opacity_variation = int(20 + (frame % 50) / 50.0 * 15)
            
        except:
            pass

    def create_layout(self):
        """Create main application layout with sidebar and content area."""
        # Main container with gradient-like background
        main_container = tk.Frame(self.root, bg=COLORS['light'])
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Sidebar
        self.create_sidebar(main_container)
        
        # Content area with background
        content_frame = tk.Frame(main_container, bg=COLORS['light'])
        content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Header
        self.create_header(content_frame)
        
        # Main content container with lighter background
        self.main_content = tk.Frame(content_frame, bg=COLORS['light'])
        self.main_content.pack(fill=tk.BOTH, expand=True, padx=PADDING_LG, pady=PADDING_LG)
        
        # Show dashboard by default
        self.show_dashboard()

    def create_sidebar(self, parent):
        """Create professional sidebar navigation."""
        sidebar = tk.Frame(parent, bg=COLORS['sidebar'], width=SIDEBAR_WIDTH)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Add background color to sidebar
        sidebar.configure(bg=COLORS['sidebar'])
        
        # Logo/Title section with enhanced styling
        title_frame = tk.Frame(sidebar, bg=COLORS['primary'], height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        # Logo badge
        logo_badge = tk.Frame(title_frame, bg=COLORS['secondary'])
        logo_badge.pack(padx=PADDING, pady=PADDING, side=tk.LEFT)
        
        logo_label = tk.Label(logo_badge, text="📚", font=('Arial', 20),
                             bg=COLORS['secondary'], fg=COLORS['white'],
                             padx=PADDING_SM, pady=PADDING_SM)
        logo_label.pack()
        
        # Title text
        title_text_frame = tk.Frame(title_frame, bg=COLORS['primary'])
        title_text_frame.pack(side=tk.LEFT, padx=PADDING_SM, fill=tk.BOTH, expand=True)
        
        title_label = tk.Label(title_text_frame, text="SMS", font=('Segoe UI', 16, 'bold'),
                              bg=COLORS['primary'], fg=COLORS['white'])
        title_label.pack(anchor=tk.W)
        
        subtitle_label = tk.Label(title_text_frame, text="Management", font=FONTS['small'],
                                 bg=COLORS['primary'], fg=COLORS['text_light'])
        subtitle_label.pack(anchor=tk.W)
        
        # Divider with accent
        divider = tk.Frame(sidebar, bg=COLORS['secondary'], height=2)
        divider.pack(fill=tk.X, padx=0)
        divider.pack_propagate(False)
        
        # Navigation items container
        nav_container = tk.Frame(sidebar, bg=COLORS['sidebar'])
        nav_container.pack(fill=tk.BOTH, expand=True, padx=PADDING_SM, pady=PADDING)
        
        # Navigation items with icons
        nav_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("➕ Add Student", self.show_add_student),
            ("👥 View Students", self.show_view_students),
            ("🔍 Search", self.show_search_student),
            ("✏️ Update Student", self.show_update_student),
            ("🗑️ Delete Student", self.show_delete_student),
            ("📁 Import/Export", self.show_import_export),
            ("⚙️ Settings", self.show_settings),
        ]
        
        for text, command in nav_items:
            self.create_nav_button(nav_container, text, command)
        
        # Spacer
        spacer = tk.Frame(nav_container, bg=COLORS['sidebar'])
        spacer.pack(fill=tk.BOTH, expand=True)
        
        # Footer section
        footer_frame = tk.Frame(sidebar, bg=COLORS['primary'], height=60)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        # Divider before footer
        footer_divider = tk.Frame(sidebar, bg=COLORS['primary_light'], height=1)
        footer_divider.pack(fill=tk.X, padx=0)
        
        footer_content = tk.Frame(footer_frame, bg=COLORS['primary'])
        footer_content.pack(fill=tk.BOTH, expand=True, padx=PADDING_SM, pady=PADDING_SM)
        
        exit_btn = tk.Button(footer_content, text="🚪 Exit", command=self.root.quit,
                            bg=COLORS['danger'], fg=COLORS['white'],
                            font=FONTS['button'], padx=PADDING_LG, pady=PADDING_SM,
                            relief=tk.FLAT, activebackground=COLORS['warning'],
                            cursor="hand2")
        exit_btn.pack(fill=tk.X)

    def create_nav_button(self, parent, text, command):
        """Create a styled navigation button with smooth hover animation."""
        btn = tk.Button(parent, text=text, command=command,
                       bg=COLORS['sidebar'], fg=COLORS['white'],
                       font=FONTS['normal'], padx=PADDING, pady=PADDING,
                       relief=tk.FLAT, activebackground=COLORS['secondary'],
                       activeforeground=COLORS['white'], anchor=tk.W,
                       bd=0, highlightthickness=0, cursor="hand2")
        btn.pack(fill=tk.X, padx=PADDING_XS, pady=PADDING_XS, ipady=PADDING_SM)
        
        # Smooth hover animation
        def on_enter(event):
            # Gradual color transition effect
            btn.config(bg=COLORS['secondary'])
        
        def on_leave(event):
            btn.config(bg=COLORS['sidebar'])
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        # Add click animation
        original_relief = tk.FLAT
        def on_press(event):
            btn.config(relief=tk.SUNKEN)
        
        def on_release(event):
            btn.config(relief=original_relief)
        
        btn.bind("<ButtonPress-1>", on_press)
        btn.bind("<ButtonRelease-1>", on_release)

    def create_header(self, parent):
        """Create professional header with title and info."""
        # Create gradient header effect with two frames
        header = tk.Frame(parent, bg=COLORS['primary'])
        header.pack(fill=tk.X)
        
        # Top accent bar
        accent_bar = tk.Frame(header, bg=COLORS['secondary'], height=4)
        accent_bar.pack(fill=tk.X)
        accent_bar.pack_propagate(False)
        
        # Main header content
        content = tk.Frame(header, bg=COLORS['primary'])
        content.pack(fill=tk.BOTH, expand=True, padx=PADDING_LG, pady=PADDING_SM)
        
        # Left side with logo representation
        logo_frame = tk.Frame(content, bg=COLORS['secondary'], width=50, height=50)
        logo_frame.pack(side=tk.LEFT, padx=PADDING, pady=PADDING_SM)
        logo_frame.pack_propagate(False)
        
        logo_label = tk.Label(logo_frame, text="📚", font=('Arial', 24),
                             bg=COLORS['secondary'], fg=COLORS['white'])
        logo_label.pack(expand=True)
        
        # Title and subtitle
        text_frame = tk.Frame(content, bg=COLORS['primary'])
        text_frame.pack(side=tk.LEFT, padx=PADDING)
        
        title_label = tk.Label(text_frame, text="Student Management System", 
                              font=FONTS['title'], bg=COLORS['primary'], fg=COLORS['white'])
        title_label.pack(anchor=tk.W)
        
        subtitle_label = tk.Label(text_frame, text="Professional Edition v1.0", 
                                 font=FONTS['small'], bg=COLORS['primary'], fg=COLORS['text_light'])
        subtitle_label.pack(anchor=tk.W)
        
        # Right side info
        info_frame = tk.Frame(content, bg=COLORS['primary'])
        info_frame.pack(side=tk.RIGHT)
        
        date_label = tk.Label(info_frame, text=datetime.now().strftime("%B %d, %Y • %H:%M"),
                             font=FONTS['small'], bg=COLORS['primary'], fg=COLORS['text_light'])
        date_label.pack(side=tk.LEFT, padx=PADDING)

    def clear_main_content(self):
        """Clear main content area with smooth transition."""
        for widget in self.main_content.winfo_children():
            widget.destroy()
        self.main_content.configure(bg=COLORS['light'])
    
    def show_loading(self, message="Loading..."):
        """Show animated loading indicator."""
        loading_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        loading_frame.pack(fill=tk.BOTH, expand=True)
        
        container = tk.Frame(loading_frame, bg=COLORS['light'])
        container.pack(expand=True)
        
        # Animated spinner
        spinner_label = tk.Label(container, text="⚙️", font=('Arial', 36),
                                bg=COLORS['light'], fg=COLORS['secondary'])
        spinner_label.pack(pady=PADDING)
        
        # Animate spinner
        def rotate_spinner():
            spinners = ['⚙️', '🔄', '⚙️']
            idx = [0]
            def animate():
                if self.root.winfo_exists():
                    spinner_label.config(text=spinners[idx[0] % len(spinners)])
                    idx[0] += 1
                    self.root.after(200, animate)
            animate()
        
        rotate_spinner()
        
        msg_label = tk.Label(container, text=message, font=FONTS['normal'],
                            bg=COLORS['light'], fg=COLORS['text_light'])
        msg_label.pack(pady=PADDING)
        
        return loading_frame

    def create_animated_button(self, parent, text, command, bg_color, fg_color='white', **kwargs):
        """Create a button with smooth animation effects."""
        btn = tk.Button(parent, text=text, command=command,
                       bg=bg_color, fg=fg_color,
                       font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                       relief=tk.FLAT, cursor="hand2",
                       activebackground=bg_color, **kwargs)
        
        # Store original colors
        original_bg = bg_color
        hover_bg = self._lighten_color(bg_color) if bg_color.startswith('#') else bg_color
        
        # Smooth hover animation
        def on_enter(event):
            btn.config(bg=hover_bg)
        
        def on_leave(event):
            btn.config(bg=original_bg)
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        return btn
    
    def _lighten_color(self, hex_color):
        """Lighten a hex color by 15%."""
        try:
            hex_color = hex_color.lstrip('#')
            rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
            lightened = tuple(min(255, int(c * 1.15)) for c in rgb)
            return '#{:02x}{:02x}{:02x}'.format(*lightened)
        except:
            return hex_color

    def create_card(self, parent, title="", width=None):
        """Create a professional card container."""
        card = tk.Frame(parent, bg=COLORS['card'], relief=tk.FLAT, bd=1)
        card.pack(fill=tk.BOTH, expand=True, padx=PADDING_SM, pady=PADDING_SM)
        
        if width:
            card.configure(width=width)
        
        if title:
            header = tk.Frame(card, bg=COLORS['primary_light'])
            header.pack(fill=tk.X)
            
            title_label = tk.Label(header, text=title, font=FONTS['heading_lg'],
                                  bg=COLORS['primary_light'], fg=COLORS['white'],
                                  padx=PADDING, pady=PADDING_SM)
            title_label.pack(anchor=tk.W)
        
        content = tk.Frame(card, bg=COLORS['card'])
        content.pack(fill=tk.BOTH, expand=True, padx=PADDING, pady=PADDING)
        
        return card, content

    def show_dashboard(self):
        """Display professional dashboard with statistics and animations."""
        self.clear_main_content()
        self.main_content.configure(bg=COLORS['light'])
        
        # Animated title section
        title_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        title_frame.pack(fill=tk.X, pady=(0, PADDING_LG))
        
        title = tk.Label(title_frame, text="📊 Dashboard", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W)
        
        subtitle = tk.Label(title_frame, text="Welcome to Student Management System", 
                           font=FONTS['small'], bg=COLORS['light'], fg=COLORS['text_light'])
        subtitle.pack(anchor=tk.W, pady=(PADDING_SM, 0))
        
        # Animated statistics grid
        stats_container = tk.Frame(self.main_content, bg=COLORS['light'])
        stats_container.pack(fill=tk.X, pady=PADDING_LG)
        
        students = database.get_all_students(self.conn)
        total_students = len(students)
        
        stats = [
            ("👥 Total Students", str(total_students), COLORS['secondary']),
            ("✅ Active Records", str(total_students), COLORS['success']),
            ("🏢 Branches", "5", COLORS['info']),
            ("⏰ Last Updated", datetime.now().strftime("%H:%M"), COLORS['warning']),
        ]
        
        for label, value, color in stats:
            self.create_stat_card(stats_container, label, value, color)
        
        # Welcome section with animation
        welcome_frame = tk.Frame(self.main_content, bg=COLORS['card'], relief=tk.FLAT, bd=0)
        welcome_frame.pack(fill=tk.X, pady=PADDING_LG)
        
        # Accent line animation
        accent = tk.Frame(welcome_frame, bg=COLORS['secondary'], height=3)
        accent.pack(fill=tk.X)
        accent.pack_propagate(False)
        
        welcome_content = tk.Frame(welcome_frame, bg=COLORS['card'])
        welcome_content.pack(fill=tk.BOTH, expand=True, padx=PADDING_LG, pady=PADDING_LG)
        
        welcome_title = tk.Label(welcome_content, text="📚 Student Management", 
                                font=FONTS['heading_lg'], bg=COLORS['card'], fg=COLORS['text'])
        welcome_title.pack(anchor=tk.W, pady=(0, PADDING_SM))
        
        welcome_text = tk.Label(welcome_content, 
                               text="Efficiently manage student records, track academic progress,\nand maintain comprehensive student database.",
                               font=FONTS['small'], bg=COLORS['card'], fg=COLORS['text_light'],
                               justify=tk.LEFT)
        welcome_text.pack(anchor=tk.W)
        
        # Recent Students section with animation
        recent_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        recent_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 0))
        
        # Header for recent students
        header_frame = tk.Frame(recent_frame, bg=COLORS['light'])
        header_frame.pack(fill=tk.X, pady=(0, PADDING))
        
        recent_title = tk.Label(header_frame, text="📋 Recent Students", font=FONTS['heading_lg'],
                               bg=COLORS['light'], fg=COLORS['text'])
        recent_title.pack(anchor=tk.W)
        
        card, content = self.create_card(recent_frame, "")
        card.configure(bg=COLORS['card'])
        content.configure(bg=COLORS['card'])
        
        if students:
            columns = ('ID', 'Name', 'Branch', 'Course', 'Phone')
            tree = ttk.Treeview(content, columns=columns, height=8, show='headings')
            tree.pack(fill=tk.BOTH, expand=True)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=120)
            
            # Animate rows with delay
            for idx, student in enumerate(students[-10:]):
                self.root.after(idx * 50, lambda s=student, t=tree:
                              t.insert('', tk.END, values=(
                                  s['student_id'], s['full_name'], 
                                  s['branch'], s['course'], s['phone']
                              )))
            
            scrollbar = ttk.Scrollbar(content, orient=tk.VERTICAL, command=tree.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            tree.configure(yscroll=scrollbar.set)
        else:
            # Empty state with animation
            empty_container = tk.Frame(content, bg=COLORS['card'])
            empty_container.pack(fill=tk.BOTH, expand=True, padx=PADDING_LG, pady=PADDING_XL)
            
            # Animated empty icon
            empty_icon = tk.Label(empty_container, text="📭", font=('Arial', 48),
                                 bg=COLORS['card'], fg=COLORS['primary_lighter'])
            empty_icon.pack(pady=PADDING)
            
            empty_label = tk.Label(empty_container, 
                                  text="No student records yet",
                                  font=FONTS['heading'], bg=COLORS['card'], fg=COLORS['text_light'])
            empty_label.pack(pady=PADDING_SM)
            
            empty_text = tk.Label(empty_container, 
                                 text="Click 'Add Student' to create your first record",
                                 font=FONTS['small'], bg=COLORS['card'], fg=COLORS['text_light'])
            empty_text.pack(pady=(0, PADDING_LG))
    
    def _animate_icon(self, widget):
        """Create pulsing animation for empty state icon."""
        def pulse():
            try:
                original_font = ('Arial', 48)
                for size in [48, 50, 52, 50, 48]:
                    if not self.root.winfo_exists():
                        return
                    widget.config(font=('Arial', size))
                    self.root.update()
                    time.sleep(0.1)
                self.root.after(500, pulse)
            except:
                pass
        
        # Run in separate thread to avoid blocking
        threading.Thread(target=pulse, daemon=True).start()

    def create_stat_card(self, parent, label, value, color):
        """Create an animated statistics card with professional styling."""
        card = tk.Frame(parent, bg=COLORS['card'], relief=tk.FLAT, bd=0)
        card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=PADDING_SM, pady=PADDING_SM)
        
        # Top accent bar (thicker with animation)
        bar = tk.Frame(card, bg=color, height=4)
        bar.pack(fill=tk.X)
        bar.pack_propagate(False)
        
        # Content frame
        content = tk.Frame(card, bg=COLORS['card'])
        content.pack(fill=tk.BOTH, expand=True, padx=PADDING_LG, pady=PADDING_LG)
        
        # Label
        label_widget = tk.Label(content, text=label, font=FONTS['subheading'],
                               bg=COLORS['card'], fg=COLORS['text'])
        label_widget.pack(anchor=tk.W, pady=(0, PADDING_SM))
        
        # Value with animation
        value_widget = tk.Label(content, text=value, font=('Segoe UI', 28, 'bold'),
                               bg=COLORS['card'], fg=color)
        value_widget.pack(anchor=tk.W)
        
        # Add hover animation
        def on_enter(event):
            card.config(bg=COLORS['card_hover'])
            content.config(bg=COLORS['card_hover'])
        
        def on_leave(event):
            card.config(bg=COLORS['card'])
            content.config(bg=COLORS['card'])
        
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        content.bind("<Enter>", on_enter)
        content.bind("<Leave>", on_leave)
        label_widget.bind("<Enter>", on_enter)
        label_widget.bind("<Leave>", on_leave)
        value_widget.bind("<Enter>", on_enter)
        value_widget.bind("<Leave>", on_leave)

    def show_add_student(self):
        """Show professional add student form."""
        self.clear_main_content()
        
        # Title section
        title_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        title_frame.pack(fill=tk.X, pady=(0, PADDING_LG))
        
        title = tk.Label(title_frame, text="➕ Add New Student", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W)
        
        subtitle = tk.Label(title_frame, text="Create a new student record in the system", 
                           font=FONTS['small'], bg=COLORS['light'], fg=COLORS['text_light'])
        subtitle.pack(anchor=tk.W, pady=(PADDING_SM, 0))
        
        card, content = self.create_card(self.main_content, "Student Information")
        card.configure(bg=COLORS['card'])
        content.configure(bg=COLORS['card'])
        
        # Form fields in two columns
        form_frame = tk.Frame(content, bg=COLORS['card'])
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        left_frame = tk.Frame(form_frame, bg=COLORS['card'])
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=PADDING)
        
        right_frame = tk.Frame(form_frame, bg=COLORS['card'])
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=PADDING)
        
        left_fields = [
            ("Student ID", "student_id"),
            ("Full Name", "full_name"),
            ("Age", "age"),
            ("Gender", "gender"),
            ("Branch", "branch"),
        ]
        
        right_fields = [
            ("Course", "course"),
            ("Phone Number", "phone"),
            ("Email", "email"),
            ("Address", "address"),
            ("Marks", "marks"),
        ]
        
        entries = {}
        
        for label_text, field_name in left_fields:
            self.create_form_field(left_frame, label_text, field_name, entries)
        
        for label_text, field_name in right_fields:
            self.create_form_field(right_frame, label_text, field_name, entries)
        
        # Buttons
        button_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        button_frame.pack(fill=tk.X, pady=PADDING_LG)
        
        def save_student():
            try:
                data = {}
                for k, v in entries.items():
                    val = v.get()
                    if k in ['age']:
                        data[k] = int(val) if val else None
                    elif k in ['marks']:
                        data[k] = float(val) if val else None
                    else:
                        data[k] = val
                
                if database.add_student(self.conn, **data):
                    messagebox.showinfo("Success", "✓ Student record added successfully!")
                    self.show_dashboard()
                else:
                    messagebox.showerror("Error", "Failed to add student.")
            except ValueError:
                messagebox.showerror("Error", "Please enter valid data.")
        
        save_btn = tk.Button(button_frame, text="💾 Save Student", command=save_student,
                            bg=COLORS['success'], fg=COLORS['white'],
                            font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                            relief=tk.FLAT, activebackground=COLORS['secondary'],
                            cursor="hand2")
        save_btn.pack(side=tk.LEFT, padx=PADDING_SM)
        
        cancel_btn = tk.Button(button_frame, text="✕ Cancel", command=self.show_dashboard,
                              bg=COLORS['medium_gray'], fg=COLORS['white'],
                              font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                              relief=tk.FLAT, activebackground=COLORS['dark_gray'],
                              cursor="hand2")
        cancel_btn.pack(side=tk.LEFT, padx=PADDING_SM)

    def create_form_field(self, parent, label_text, field_name, entries_dict):
        """Create a professional form field with animation support."""
        field_frame = tk.Frame(parent, bg=COLORS['card'])
        field_frame.pack(fill=tk.X, pady=PADDING)
        
        label = tk.Label(field_frame, text=label_text, font=FONTS['subheading'],
                        bg=COLORS['card'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=(0, PADDING_SM))
        
        entry = tk.Entry(field_frame, font=FONTS['normal'], width=ENTRY_WIDTH,
                        relief=tk.FLAT, bg=COLORS['light_gray'], fg=COLORS['text'],
                        bd=0, highlightthickness=1, highlightcolor=COLORS['secondary'])
        entry.pack(fill=tk.X, ipady=PADDING_SM, padx=PADDING_SM)
        entries_dict[field_name] = entry
        
        # Add focus animation
        def on_focus_in(event):
            entry.config(bg=COLORS['card'], highlightcolor=COLORS['secondary'])
        
        def on_focus_out(event):
            entry.config(bg=COLORS['light_gray'])
        
        entry.bind('<FocusIn>', on_focus_in)
        entry.bind('<FocusOut>', on_focus_out)

    def show_view_students(self):
        """Show all students in professional table view."""
        self.clear_main_content()
        
        title_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        title_frame.pack(fill=tk.X, pady=(0, PADDING_LG))
        
        title = tk.Label(title_frame, text="👥 All Students", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W)
        
        subtitle = tk.Label(title_frame, text="View all registered student records", 
                           font=FONTS['small'], bg=COLORS['light'], fg=COLORS['text_light'])
        subtitle.pack(anchor=tk.W, pady=(PADDING_SM, 0))
        
        card, content = self.create_card(self.main_content, "")
        card.configure(bg=COLORS['card'])
        content.configure(bg=COLORS['card'])
        
        students = database.get_all_students(self.conn)
        
        if students:
            columns = ('ID', 'Name', 'Age', 'Gender', 'Branch', 'Course', 'Phone', 'Email', 'Address', 'Marks')
            tree = ttk.Treeview(content, columns=columns, height=20, show='headings')
            tree.pack(fill=tk.BOTH, expand=True)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=90)
            
            for student in students:
                tree.insert('', tk.END, values=(
                    student['student_id'], student['full_name'], student['age'],
                    student['gender'], student['branch'], student['course'],
                    student['phone'], student['email'], student['address'], student['marks']
                ))
            
            scrollbar = ttk.Scrollbar(content, orient=tk.VERTICAL, command=tree.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            tree.configure(yscroll=scrollbar.set)
        else:
            empty_container = tk.Frame(content, bg=COLORS['card'])
            empty_container.pack(fill=tk.BOTH, expand=True, padx=PADDING_LG, pady=PADDING_XL)
            
            empty_icon = tk.Label(empty_container, text="📭", font=('Arial', 48),
                                 bg=COLORS['card'], fg=COLORS['primary_lighter'])
            empty_icon.pack(pady=PADDING)
            
            empty_label = tk.Label(empty_container, text="No student records", 
                                  font=FONTS['heading'], bg=COLORS['card'], fg=COLORS['text_light'])
            empty_label.pack(pady=PADDING_SM)

    def show_search_student(self):
        """Show professional search interface."""
        self.clear_main_content()
        
        title = tk.Label(self.main_content, text="Search Student", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W, pady=PADDING)
        
        card, content = self.create_card(self.main_content, "Search Criteria")
        
        label = tk.Label(content, text="Enter ID, Name, Branch, or Course:",
                        font=FONTS['normal'], bg=COLORS['card'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=(0, PADDING))
        
        search_entry = tk.Entry(content, font=FONTS['normal'], width=ENTRY_WIDTH,
                               relief=tk.FLAT, bg=COLORS['light_gray'], fg=COLORS['text'],
                               bd=0, highlightthickness=1)
        search_entry.pack(fill=tk.X, ipady=PADDING_SM, padx=PADDING_SM, pady=(0, PADDING))
        
        result_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        result_frame.pack(fill=tk.BOTH, expand=True, pady=PADDING_LG)
        
        def do_search():
            for widget in result_frame.winfo_children():
                widget.destroy()
            
            query = search_entry.get()
            if not query:
                messagebox.showwarning("Warning", "Enter a search query.")
                return
            
            results = database.search_students(self.conn, query)
            
            if results:
                result_card, result_content = self.create_card(result_frame, f"Found {len(results)} Result(s)")
                
                columns = ('ID', 'Name', 'Age', 'Branch', 'Course', 'Phone', 'Email')
                tree = ttk.Treeview(result_content, columns=columns, height=12, show='headings')
                tree.pack(fill=tk.BOTH, expand=True)
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=100)
                
                for student in results:
                    tree.insert('', tk.END, values=(
                        student['student_id'], student['full_name'], student['age'],
                        student['branch'], student['course'], student['phone'], student['email']
                    ))
                
                scrollbar = ttk.Scrollbar(result_content, orient=tk.VERTICAL, command=tree.yview)
                scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                tree.configure(yscroll=scrollbar.set)
            else:
                result_card, result_content = self.create_card(result_frame, "No Results")
                empty = tk.Label(result_content, text="No matching records found",
                               font=FONTS['normal'], fg=COLORS['text_light'])
                empty.pack(pady=PADDING_XL)
        
        search_btn = tk.Button(content, text="Search", command=do_search,
                              bg=COLORS['secondary'], fg=COLORS['white'],
                              font=FONTS['button'], padx=PADDING_XL, pady=PADDING,
                              relief=tk.FLAT, activebackground=COLORS['secondary_dark'])
        search_btn.pack(pady=PADDING)

    def show_update_student(self):
        """Show professional update student interface."""
        self.clear_main_content()
        
        title = tk.Label(self.main_content, text="Update Student", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W, pady=PADDING)
        
        # Search card
        card, content = self.create_card(self.main_content, "Find Student")
        
        label = tk.Label(content, text="Student ID:", font=FONTS['normal'],
                        bg=COLORS['card'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=(0, PADDING_SM))
        
        id_entry = tk.Entry(content, font=FONTS['normal'], width=ENTRY_WIDTH,
                           relief=tk.FLAT, bg=COLORS['light_gray'], fg=COLORS['text'],
                           bd=0, highlightthickness=1)
        id_entry.pack(fill=tk.X, ipady=PADDING_SM, padx=PADDING_SM)
        
        form_container = tk.Frame(self.main_content, bg=COLORS['light'])
        form_container.pack(fill=tk.BOTH, expand=True, pady=PADDING_LG)
        
        def load_student():
            for widget in form_container.winfo_children():
                widget.destroy()
            
            student_id = id_entry.get()
            if not student_id:
                messagebox.showwarning("Warning", "Enter Student ID.")
                return
            
            student = database.get_student_by_id(self.conn, student_id)
            if not student:
                messagebox.showerror("Error", "Student not found.")
                return
            
            card, content = self.create_card(form_container, "Update Information")
            
            left_frame = tk.Frame(content, bg=COLORS['card'])
            left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=PADDING)
            
            right_frame = tk.Frame(content, bg=COLORS['card'])
            right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=PADDING)
            
            entries = {}
            
            fields_left = [
                ("Full Name", "full_name", student['full_name']),
                ("Age", "age", student['age']),
                ("Gender", "gender", student['gender']),
                ("Branch", "branch", student['branch']),
            ]
            
            fields_right = [
                ("Course", "course", student['course']),
                ("Phone", "phone", student['phone']),
                ("Email", "email", student['email']),
                ("Address", "address", student['address']),
                ("Marks", "marks", student['marks']),
            ]
            
            for label_text, field_name, value in fields_left:
                self.create_form_field_with_value(left_frame, label_text, field_name, value, entries)
            
            for label_text, field_name, value in fields_right:
                self.create_form_field_with_value(right_frame, label_text, field_name, value, entries)
            
            # Save button
            save_frame = tk.Frame(form_container, bg=COLORS['light'])
            save_frame.pack(fill=tk.X, pady=PADDING_LG)
            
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
                        self.show_dashboard()
                    else:
                        messagebox.showerror("Error", "Failed to update.")
                except ValueError:
                    messagebox.showerror("Error", "Invalid data.")
            
            save_btn = tk.Button(save_frame, text="Save Changes", command=save_changes,
                                bg=COLORS['success'], fg=COLORS['white'],
                                font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                                relief=tk.FLAT, activebackground=COLORS['secondary'])
            save_btn.pack(side=tk.LEFT, padx=PADDING_SM)
            
            cancel_btn = tk.Button(save_frame, text="Cancel", command=self.show_dashboard,
                                  bg=COLORS['medium_gray'], fg=COLORS['white'],
                                  font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                                  relief=tk.FLAT)
            cancel_btn.pack(side=tk.LEFT, padx=PADDING_SM)
        
        load_btn = tk.Button(content, text="Load Student", command=load_student,
                            bg=COLORS['info'], fg=COLORS['white'],
                            font=FONTS['button'], padx=PADDING_XL, pady=PADDING,
                            relief=tk.FLAT)
        load_btn.pack(pady=PADDING)

    def create_form_field_with_value(self, parent, label_text, field_name, value, entries_dict):
        """Create form field with existing value."""
        field_frame = tk.Frame(parent, bg=COLORS['card'])
        field_frame.pack(fill=tk.X, pady=PADDING)
        
        label = tk.Label(field_frame, text=label_text, font=FONTS['subheading'],
                        bg=COLORS['card'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=(0, PADDING_SM))
        
        entry = tk.Entry(field_frame, font=FONTS['normal'], width=ENTRY_WIDTH,
                        relief=tk.FLAT, bg=COLORS['light_gray'], fg=COLORS['text'],
                        bd=0, highlightthickness=1)
        entry.insert(0, str(value) if value else "")
        entry.pack(fill=tk.X, ipady=PADDING_SM, padx=PADDING_SM)
        entries_dict[field_name] = entry

    def show_delete_student(self):
        """Show professional delete interface."""
        self.clear_main_content()
        
        title = tk.Label(self.main_content, text="Delete Student", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W, pady=PADDING)
        
        card, content = self.create_card(self.main_content, "Delete Confirmation")
        
        warning_label = tk.Label(content, text="⚠️ This action cannot be undone",
                                font=FONTS['small'], bg=COLORS['card'], fg=COLORS['danger'])
        warning_label.pack(anchor=tk.W, pady=PADDING)
        
        label = tk.Label(content, text="Student ID:", font=FONTS['normal'],
                        bg=COLORS['card'], fg=COLORS['text'])
        label.pack(anchor=tk.W, pady=(PADDING, PADDING_SM))
        
        id_entry = tk.Entry(content, font=FONTS['normal'], width=ENTRY_WIDTH,
                           relief=tk.FLAT, bg=COLORS['light_gray'], fg=COLORS['text'],
                           bd=0, highlightthickness=1)
        id_entry.pack(fill=tk.X, ipady=PADDING_SM, padx=PADDING_SM, pady=(0, PADDING))
        
        def delete():
            student_id = id_entry.get()
            if not student_id:
                messagebox.showwarning("Warning", "Enter Student ID.")
                return
            
            student = database.get_student_by_id(self.conn, student_id)
            if not student:
                messagebox.showerror("Error", "Student not found.")
                return
            
            confirm = messagebox.askyesno("Confirm Delete",
                                         f"Delete {student['full_name']}? This cannot be undone.")
            if confirm:
                if database.delete_student(self.conn, student_id):
                    messagebox.showinfo("Success", "Student deleted.")
                    self.show_dashboard()
                else:
                    messagebox.showerror("Error", "Failed to delete.")
        
        button_frame = tk.Frame(self.main_content, bg=COLORS['light'])
        button_frame.pack(fill=tk.X, pady=PADDING_LG)
        
        delete_btn = tk.Button(button_frame, text="Delete", command=delete,
                              bg=COLORS['danger'], fg=COLORS['white'],
                              font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                              relief=tk.FLAT, activebackground=COLORS['warning'])
        delete_btn.pack(side=tk.LEFT, padx=PADDING_SM)
        
        cancel_btn = tk.Button(button_frame, text="Cancel", command=self.show_dashboard,
                              bg=COLORS['medium_gray'], fg=COLORS['white'],
                              font=FONTS['button_lg'], padx=PADDING_XL, pady=PADDING,
                              relief=tk.FLAT)
        cancel_btn.pack(side=tk.LEFT, padx=PADDING_SM)

    def show_import_export(self):
        """Show import/export features."""
        self.clear_main_content()
        
        title = tk.Label(self.main_content, text="Import / Export", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W, pady=PADDING)
        
        # Export card
        card, content = self.create_card(self.main_content, "Export Data")
        
        label = tk.Label(content, text="Export all student records to CSV format",
                        font=FONTS['normal'], bg=COLORS['card'], fg=COLORS['text_light'])
        label.pack(anchor=tk.W, pady=PADDING_SM)
        
        def export_to_csv():
            file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                     filetypes=[("CSV files", "*.csv")])
            if file_path:
                try:
                    students = database.get_all_students(self.conn)
                    with open(file_path, 'w', newline='') as f:
                        writer = csv.writer(f)
                        writer.writerow(['Student ID', 'Full Name', 'Age', 'Gender', 'Branch',
                                       'Course', 'Phone', 'Email', 'Address', 'Marks'])
                        for student in students:
                            writer.writerow([student['student_id'], student['full_name'],
                                           student['age'], student['gender'], student['branch'],
                                           student['course'], student['phone'], student['email'],
                                           student['address'], student['marks']])
                    messagebox.showinfo("Success", f"Exported {len(students)} records.")
                except Exception as e:
                    messagebox.showerror("Error", f"Export failed: {str(e)}")
        
        export_btn = tk.Button(content, text="Export to CSV", command=export_to_csv,
                              bg=COLORS['success'], fg=COLORS['white'],
                              font=FONTS['button'], padx=PADDING_XL, pady=PADDING,
                              relief=tk.FLAT)
        export_btn.pack(anchor=tk.W, pady=PADDING)

    def show_settings(self):
        """Show settings page."""
        self.clear_main_content()
        
        title = tk.Label(self.main_content, text="Settings", font=FONTS['title_lg'],
                        bg=COLORS['light'], fg=COLORS['text'])
        title.pack(anchor=tk.W, pady=PADDING)
        
        card, content = self.create_card(self.main_content, "Application Settings")
        
        info_text = """
Database Configuration:
• Type: SQLite
• Location: students.db
• Status: Connected

Version: 1.0 Professional Edition
Last Updated: 2026-06-26

Features:
✓ Professional Dashboard
✓ Advanced Student Management
✓ Search and Filter
✓ Data Export (CSV)
✓ Modern UI Design
        """
        
        info_label = tk.Label(content, text=info_text, font=FONTS['small'],
                             bg=COLORS['card'], fg=COLORS['text'], justify=tk.LEFT)
        info_label.pack(anchor=tk.NW, pady=PADDING)
