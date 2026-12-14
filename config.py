# Professional Enterprise Configuration and Styling

# Database Configuration
DB_NAME = 'students.db'
DB_TYPE = 'sqlite'  # 'sqlite' or 'mysql'

# MySQL Configuration (if using MySQL)
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'student_system'
}

# Desktop UI color palette
COLORS = {
    'primary': '#101B2D',
    'primary_light': '#1E2D43',
    'primary_lighter': '#34445C',
    'secondary': '#38BDF8',
    'secondary_light': '#7DD3FC',
    'secondary_dark': '#0284C7',
    'success': '#34D399',
    'success_light': '#6EE7B7',
    'warning': '#FBBF24',
    'danger': '#FB7185',
    'info': '#22D3EE',
    'white': '#F1F5F9',
    'light': '#0B1220',
    'light_gray': '#1E293B',
    'medium_gray': '#334155',
    'dark_gray': '#64748B',
    'text': '#F1F5F9',
    'text_light': '#A8B5C7',
    'border': '#26364B',
    'background': '#0B1220',
    'sidebar': '#09111F',
    'card': '#111E31',
    'card_hover': '#172942',
}

# Professional Typography
FONTS = {
    'title_lg': ('Segoe UI', 24, 'bold'),
    'title': ('Segoe UI', 18, 'bold'),
    'heading_lg': ('Segoe UI', 14, 'bold'),
    'heading': ('Segoe UI', 12, 'bold'),
    'subheading': ('Segoe UI', 11, 'bold'),
    'normal': ('Segoe UI', 10),
    'small': ('Segoe UI', 9),
    'tiny': ('Segoe UI', 8),
    'button': ('Segoe UI', 10, 'bold'),
    'button_lg': ('Segoe UI', 11, 'bold'),
}

# Window Configuration
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
SIDEBAR_WIDTH = 250

# Layout Configuration
PADDING_XL = 20
PADDING_LG = 16
PADDING = 12
PADDING_SM = 8
PADDING_XS = 4

# Component Sizing
ENTRY_WIDTH = 35
BUTTON_WIDTH = 14
ICON_SIZE = 20
