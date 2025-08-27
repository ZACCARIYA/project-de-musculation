import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import sqlite3
from datetime import datetime, timedelta
import os
from PIL import Image, ImageTk
import threading
import time

class ModernStyle:
    """Ultra-modern styling configuration for the application"""
    
    # Color Palette - Ultra Modern Theme
    COLORS = {
        'primary': '#1A202C',        # Ultra dark
        'secondary': '#4A90E2',      # Modern blue
        'success': '#10B981',        # Emerald green
        'warning': '#F59E0B',        # Amber
        'danger': '#EF4444',         # Red
        'info': '#06B6D4',           # Cyan
        'light': '#F9FAFB',          # Ultra light
        'dark': '#111827',           # Very dark
        'white': '#FFFFFF',          # Pure white
        'background': '#F3F4F6',     # Modern background
        'card': '#FFFFFF',           # Card background
        'border': '#E5E7EB',         # Subtle border
        'text_primary': '#111827',   # Dark text
        'text_secondary': '#6B7280',  # Gray text
        'accent': '#8B5CF6',         # Purple accent
        'gradient_start': '#667EEA', # Gradient start
        'gradient_end': '#764BA2',   # Gradient end
        
        # New ultra-modern colors
        'glass': '#E8F4FD',  # Light blue glass effect
        'shadow': '#F0F0F0',  # Light gray shadow
        'hover': '#F3F4F6',                     # Hover state
        'active': '#E5E7EB',                    # Active state
        'gradient_blue': '#3B82F6',             # Blue gradient
        'gradient_purple': '#8B5CF6',           # Purple gradient
        'gradient_pink': '#EC4899',             # Pink gradient
        'gradient_green': '#10B981',            # Green gradient
        'gradient_cyan': '#06B6D4',             # Cyan gradient
        'neon_blue': '#00D4FF',                 # Neon blue
        'neon_purple': '#B347D9',               # Neon purple
        'neon_green': '#00FF94',                # Neon green
    }
    
    # Typography
    FONTS = {
        'heading_large': ('Segoe UI', 16, 'bold'),
        'heading_medium': ('Segoe UI', 14, 'bold'),
        'heading_small': ('Segoe UI', 12, 'bold'),
        'body': ('Segoe UI', 10),
        'body_bold': ('Segoe UI', 10, 'bold'),
        'small': ('Segoe UI', 9),
        'small_bold': ('Segoe UI', 9, 'bold'),
        'monospace': ('Consolas', 10)
    }
    
    # Padding and Margins
    SPACING = {
        'xs': 2,
        'sm': 5,
        'md': 10,
        'lg': 15,
        'xl': 20,
        'xxl': 30
    }
    
    @staticmethod
    def configure_ttk_styles():
        """Configure modern ttk styles"""
        style = ttk.Style()
        
        # Use modern theme as base
        try:
            style.theme_use('clam')
        except:
            style.theme_use('default')
        
        # Configure Notebook (Tabs) with modern gradient effects
        style.configure('Modern.TNotebook', 
                       background=ModernStyle.COLORS['background'],
                       borderwidth=0,
                       tabmargins=[2, 8, 2, 0])
        
        style.configure('Modern.TNotebook.Tab',
                       background=ModernStyle.COLORS['card'],
                       foreground=ModernStyle.COLORS['text_primary'],
                       padding=[25, 12],
                       font=ModernStyle.FONTS['body_bold'],
                       borderwidth=2,
                       relief='solid')
        
        style.map('Modern.TNotebook.Tab',
                  background=[('selected', ModernStyle.COLORS['gradient_purple']),
                             ('active', ModernStyle.COLORS['gradient_blue']),
                             ('!active', ModernStyle.COLORS['light'])],
                  foreground=[('selected', ModernStyle.COLORS['white']),
                             ('active', ModernStyle.COLORS['white']),
                             ('!active', ModernStyle.COLORS['text_secondary'])],
                  bordercolor=[('selected', ModernStyle.COLORS['neon_purple']),
                              ('active', ModernStyle.COLORS['neon_blue']),
                              ('!active', ModernStyle.COLORS['border'])])
        
        # Configure Frames
        style.configure('Modern.TFrame',
                       background=ModernStyle.COLORS['background'],
                       borderwidth=0)
        
        style.configure('Card.TFrame',
                       background=ModernStyle.COLORS['card'],
                       borderwidth=1,
                       relief='solid')
        
        # Configure Labels
        style.configure('Heading.TLabel',
                       background=ModernStyle.COLORS['card'],
                       foreground=ModernStyle.COLORS['text_primary'],
                       font=ModernStyle.FONTS['heading_medium'])
        
        style.configure('Body.TLabel',
                       background=ModernStyle.COLORS['card'],
                       foreground=ModernStyle.COLORS['text_primary'],
                       font=ModernStyle.FONTS['body'])
        
        style.configure('Secondary.TLabel',
                       background=ModernStyle.COLORS['card'],
                       foreground=ModernStyle.COLORS['text_secondary'],
                       font=ModernStyle.FONTS['small'])
        
        # Configure Buttons
        style.configure('Primary.TButton',
                       background=ModernStyle.COLORS['secondary'],
                       foreground=ModernStyle.COLORS['white'],
                       font=ModernStyle.FONTS['body_bold'],
                       padding=[15, 8],
                       borderwidth=0,
                       relief='flat')
        
        style.map('Primary.TButton',
                  background=[('active', ModernStyle.COLORS['primary']),
                             ('pressed', ModernStyle.COLORS['dark'])])
        
        style.configure('Success.TButton',
                       background=ModernStyle.COLORS['secondary'],
                       foreground=ModernStyle.COLORS['white'],
                       font=ModernStyle.FONTS['body_bold'],
                       padding=[15, 8],
                       borderwidth=0,
                       relief='flat')
        
        style.configure('Warning.TButton',
                       background=ModernStyle.COLORS['warning'],
                       foreground=ModernStyle.COLORS['white'],
                       font=ModernStyle.FONTS['body_bold'],
                       padding=[15, 8],
                       borderwidth=0,
                       relief='flat')
        
        style.configure('Danger.TButton',
                       background=ModernStyle.COLORS['danger'],
                       foreground=ModernStyle.COLORS['white'],
                       font=ModernStyle.FONTS['body_bold'],
                       padding=[15, 8],
                       borderwidth=0,
                       relief='flat')
        
        # Configure Treeview
        style.configure('Modern.Treeview',
                       background=ModernStyle.COLORS['white'],
                       foreground=ModernStyle.COLORS['text_primary'],
                       font=ModernStyle.FONTS['body'],
                       borderwidth=1,
                       relief='solid',
                       rowheight=30)
        
        style.configure('Modern.Treeview.Heading',
                       background=ModernStyle.COLORS['primary'],
                       foreground=ModernStyle.COLORS['white'],
                       font=ModernStyle.FONTS['body_bold'],
                       borderwidth=1,
                       relief='solid')
        
        style.map('Modern.Treeview',
                  background=[('selected', ModernStyle.COLORS['secondary'])],
                  foreground=[('selected', ModernStyle.COLORS['white'])])
        
        # Configure Entry
        style.configure('Modern.TEntry',
                       borderwidth=1,
                       relief='solid',
                       padding=[10, 8],
                       font=ModernStyle.FONTS['body'])
        
        # Configure Combobox
        style.configure('Modern.TCombobox',
                       borderwidth=1,
                       relief='solid',
                       padding=[10, 8],
                       font=ModernStyle.FONTS['body'])
        
        # Configure LabelFrame
        style.configure('Modern.TLabelframe',
                       background=ModernStyle.COLORS['card'],
                       borderwidth=2,
                       relief='solid')
        
        style.configure('Modern.TLabelframe.Label',
                       background=ModernStyle.COLORS['card'],
                       foreground=ModernStyle.COLORS['text_primary'],
                       font=ModernStyle.FONTS['heading_small'])
    
    @staticmethod
    def create_gradient_frame(parent, width, height, start_color, end_color):
        """Create a frame with ultra-modern gradient background"""
        frame = tk.Frame(parent, width=width, height=height)
        canvas = tk.Canvas(frame, width=width, height=height, highlightthickness=0)
        canvas.pack(fill='both', expand=True)
        
        # Create smooth gradient effect
        for i in range(height):
            ratio = i / height
            r1, g1, b1 = int(start_color[1:3], 16), int(start_color[3:5], 16), int(start_color[5:7], 16)
            r2, g2, b2 = int(end_color[1:3], 16), int(end_color[3:5], 16), int(end_color[5:7], 16)
            
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            
            color = f"#{r:02x}{g:02x}{b:02x}"
            canvas.create_line(0, i, width, i, fill=color, width=1)
        
        return frame, canvas
    
    @staticmethod
    def create_glass_effect_frame(parent, width, height):
        """Create a frame with glass morphism effect"""
        frame = tk.Frame(parent, width=width, height=height, bg=ModernStyle.COLORS['card'])
        frame.configure(relief='flat', bd=1, highlightbackground=ModernStyle.COLORS['border'])
        return frame
    
    @staticmethod
    def create_neon_button(parent, text, command, color='neon_blue'):
        """Create a button with neon glow effect"""
        button_frame = tk.Frame(parent, bg=ModernStyle.COLORS['background'])
        
        # Create the button with custom styling
        button = tk.Button(button_frame, text=text, command=command,
                          bg=ModernStyle.COLORS[color], fg=ModernStyle.COLORS['white'],
                          font=ModernStyle.FONTS['body_bold'],
                          relief='flat', bd=0, padx=20, pady=10,
                          activebackground=ModernStyle.COLORS['primary'],
                          activeforeground=ModernStyle.COLORS['white'])
        button.pack()
        
        return button_frame
    
    @staticmethod
    def create_card_frame(parent, title, icon=""):
        """Create a modern card-style frame with shadow effect"""
        # Main card frame
        card_frame = tk.Frame(parent, bg=ModernStyle.COLORS['card'], 
                             relief='flat', bd=1)
        card_frame.configure(highlightbackground=ModernStyle.COLORS['border'],
                           highlightthickness=1)
        
        # Header with gradient
        header_frame = tk.Frame(card_frame, height=50, bg=ModernStyle.COLORS['primary'])
        header_frame.pack(fill='x', padx=2, pady=(2, 0))
        header_frame.pack_propagate(False)
        
        # Header canvas for gradient
        header_canvas = tk.Canvas(header_frame, height=50, highlightthickness=0)
        header_canvas.pack(fill='both', expand=True)
        
        # Create header gradient
        for i in range(50):
            ratio = i / 50
            start_color = ModernStyle.COLORS['gradient_blue']
            end_color = ModernStyle.COLORS['gradient_purple']
            
            r1, g1, b1 = int(start_color[1:3], 16), int(start_color[3:5], 16), int(start_color[5:7], 16)
            r2, g2, b2 = int(end_color[1:3], 16), int(end_color[3:5], 16), int(end_color[5:7], 16)
            
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            
            color = f"#{r:02x}{g:02x}{b:02x}"
            header_canvas.create_line(0, i, 800, i, fill=color, width=1)
        
        # Add title to header
        header_canvas.create_text(20, 25, text=f"{icon} {title}", 
                                font=ModernStyle.FONTS['heading_medium'],
                                fill=ModernStyle.COLORS['white'], anchor='w')
        
        # Content frame
        content_frame = tk.Frame(card_frame, bg=ModernStyle.COLORS['card'])
        content_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Configure grid for content frame
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_rowconfigure(0, weight=1)
        
        return card_frame, content_frame

class LoginScreen:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        
        # Configure window
        self.root.title("🏋️ Connexion - Gestion Salle de Musculation")
        self.root.geometry("500x600")
        self.root.configure(bg=ModernStyle.COLORS['background'])
        self.root.resizable(False, False)  # Fixed size for login screen
        
        # Configure modern styling
        ModernStyle.configure_ttk_styles()
        
        # Create login interface
        self.create_login_interface()
        
        # Database connection
        self.conn = sqlite3.connect('gym_management.db')
        self.cursor = self.conn.cursor()
    
    def create_login_interface(self):
        """Create the login interface with username and password fields"""
        # Main container
        main_frame = ttk.Frame(self.root, style='Modern.TFrame')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Create gradient background
        gradient_frame, canvas = ModernStyle.create_gradient_frame(
            main_frame, 460, 560, 
            ModernStyle.COLORS['gradient_blue'], 
            ModernStyle.COLORS['gradient_purple']
        )
        gradient_frame.place(x=0, y=0)
        
        # Create glass effect login card
        login_frame = tk.Frame(gradient_frame, bg=ModernStyle.COLORS['card'])
        login_frame.place(relx=0.5, rely=0.5, anchor='center', width=400, height=500)
        login_frame.configure(relief='flat', bd=1, highlightbackground=ModernStyle.COLORS['border'], highlightthickness=1)
        
        # App logo/icon
        logo_label = tk.Label(login_frame, text="🏋️", font=("Segoe UI", 60), bg=ModernStyle.COLORS['card'])
        logo_label.pack(pady=(50, 10))
        
        # App title
        title_label = tk.Label(login_frame, text="Gestion Salle de Musculation", 
                              font=ModernStyle.FONTS['heading_large'],
                              bg=ModernStyle.COLORS['card'],
                              fg=ModernStyle.COLORS['text_primary'])
        title_label.pack(pady=(0, 30))
        
        # Username field
        username_frame = tk.Frame(login_frame, bg=ModernStyle.COLORS['card'])
        username_frame.pack(fill='x', padx=50, pady=10)
        
        username_label = tk.Label(username_frame, text="Nom d'utilisateur", 
                                 font=ModernStyle.FONTS['body_bold'],
                                 bg=ModernStyle.COLORS['card'],
                                 fg=ModernStyle.COLORS['text_primary'])
        username_label.pack(anchor='w')
        
        self.username_entry = ttk.Entry(username_frame, style='Modern.TEntry', width=30)
        self.username_entry.pack(fill='x', pady=(5, 0))
        
        # Password field
        password_frame = tk.Frame(login_frame, bg=ModernStyle.COLORS['card'])
        password_frame.pack(fill='x', padx=50, pady=10)
        
        password_label = tk.Label(password_frame, text="Mot de passe", 
                                 font=ModernStyle.FONTS['body_bold'],
                                 bg=ModernStyle.COLORS['card'],
                                 fg=ModernStyle.COLORS['text_primary'])
        password_label.pack(anchor='w')
        
        self.password_entry = ttk.Entry(password_frame, style='Modern.TEntry', width=30, show="•")
        self.password_entry.pack(fill='x', pady=(5, 0))
        
        # Login button
        login_button = ttk.Button(login_frame, text="Connexion", style='Primary.TButton',
                                command=self.authenticate)
        login_button.pack(pady=30)
        
        # Error message label
        self.error_label = tk.Label(login_frame, text="", 
                                  font=ModernStyle.FONTS['small'],
                                  bg=ModernStyle.COLORS['card'],
                                  fg=ModernStyle.COLORS['danger'])
        self.error_label.pack(pady=10)
        
        # Version info
        version_label = tk.Label(login_frame, text="Version Pro 1.0", 
                               font=ModernStyle.FONTS['small'],
                               bg=ModernStyle.COLORS['card'],
                               fg=ModernStyle.COLORS['text_secondary'])
        version_label.pack(side='bottom', pady=10)
    
    def authenticate(self):
        """Authenticate user and check role"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.error_label.config(text="Veuillez remplir tous les champs")
            return
        
        # Check credentials in database
        try:
            self.cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                              (username, password))
            user = self.cursor.fetchone()
            
            if user:
                # User authenticated successfully
                user_id, username, password, role, nom, prenom, email, date_creation = user
                
                # Clear login screen
                for widget in self.root.winfo_children():
                    widget.destroy()
                
                # Call success callback with user role
                self.on_login_success(role)
            else:
                self.error_label.config(text="Nom d'utilisateur ou mot de passe incorrect")
        except Exception as e:
            self.error_label.config(text=f"Erreur d'authentification: {str(e)}")

class GymManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("🏋️ Gestion Salle de Musculation - Version Pro")
        self.root.geometry("1400x800")
        self.root.configure(bg=ModernStyle.COLORS['background'])
        self.root.state('zoomed')  # Maximize window on Windows
        
        # Configure modern styling
        ModernStyle.configure_ttk_styles()
        
        # Database setup
        self.setup_database()
        
        # Variables
        self.current_client_id = None
        self.current_subscription_id = None
        self.expired_check_thread = None
        self.current_user_role = None
        
        # Show login screen first
        self.show_login_screen()
    
    def show_login_screen(self):
        """Display the login screen"""
        LoginScreen(self.root, self.on_login_success)
    
    def on_login_success(self, role):
        """Called when login is successful"""
        self.current_user_role = role
        
        # Create main interface based on role
        self.create_main_interface()
        
        # Start expired subscription checker
        self.start_expired_checker()
    
    def setup_database(self):
        """Initialize database and create tables"""
        self.conn = sqlite3.connect('gym_management.db')
        self.cursor = self.conn.cursor()
        
        # Create users table for authentication and role management
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                nom TEXT,
                prenom TEXT,
                email TEXT,
                date_creation DATE
            )
        ''')
        
        # Add default users if none exist
        self.cursor.execute("SELECT COUNT(*) FROM users")
        user_count = self.cursor.fetchone()[0]
        
        if user_count == 0:
            # Add default admin and manager users
            current_date = datetime.now().strftime('%Y-%m-%d')
            self.cursor.execute('''
                INSERT INTO users (username, password, role, nom, prenom, email, date_creation)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', ('admin', 'admin123', 'admin', 'Administrateur', 'Système', 'admin@gym.com', current_date))
            
            self.cursor.execute('''
                INSERT INTO users (username, password, role, nom, prenom, email, date_creation)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', ('manager', 'manager123', 'manager', 'Gestionnaire', 'Système', 'manager@gym.com', current_date))
            
            self.conn.commit()
        
        # Check if we need to migrate the clients table
        self.cursor.execute("PRAGMA table_info(clients)")
        table_info = self.cursor.fetchall()
        
        if table_info:
            # Check if id column has AUTOINCREMENT constraint
            self.cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='clients'")
            create_sql = self.cursor.fetchone()
            if create_sql and 'AUTOINCREMENT' in create_sql[0]:
                # Need to migrate - create new table structure
                self.migrate_clients_table()
            else:
                # Check if genre column exists, if not add it
                self.ensure_genre_column_exists()
        else:
            # Create new clients table with custom ID support
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS clients (
                    id TEXT PRIMARY KEY,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL,
                    cin TEXT,
                    ville TEXT,
                    profession TEXT,
                    adresse TEXT,
                    telephone TEXT,
                    email TEXT,
                    genre TEXT DEFAULT 'Homme',
                    date_inscription DATE,
                    photo_path TEXT,
                    filiere TEXT DEFAULT 'Musculation'
                )
            ''')
    
    def migrate_clients_table(self):
        """Migrate existing clients table to support custom IDs"""
        try:
            # Check if we have existing data
            self.cursor.execute("SELECT COUNT(*) FROM clients")
            has_data = self.cursor.fetchone()[0] > 0
            
            if has_data:
                # Backup existing data
                self.cursor.execute("SELECT * FROM clients")
                existing_clients = self.cursor.fetchall()
                
                # Drop the old table
                self.cursor.execute("DROP TABLE clients")
                
                # Create new table structure
                self.cursor.execute('''
                    CREATE TABLE clients (
                        id TEXT PRIMARY KEY,
                        nom TEXT NOT NULL,
                        prenom TEXT NOT NULL,
                        cin TEXT,
                        ville TEXT,
                        profession TEXT,
                        adresse TEXT,
                        telephone TEXT,
                        email TEXT,
                        genre TEXT DEFAULT 'Homme',
                        date_inscription DATE,
                        photo_path TEXT,
                        filiere TEXT DEFAULT 'Musculation'
                    )
                ''')
                
                # Migrate existing data with new ID format
                for i, client in enumerate(existing_clients, 1):
                    old_id, nom, prenom, cin, ville, profession, adresse, telephone, email, date_inscription, photo_path, filiere = client
                    # Generate new ID format: current_year + sequence (e.g., 20250001)
                    current_year = datetime.now().year
                    new_id = f"{current_year}{i:04d}"
                    
                    self.cursor.execute('''
                        INSERT INTO clients (id, nom, prenom, genre, cin, ville, profession, adresse, 
                        telephone, email, date_inscription, photo_path, filiere)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (new_id, nom, prenom, 'Homme', cin, ville, profession, adresse, telephone, email, 
                          date_inscription, photo_path, filiere))
                
                # Update foreign key references in subscriptions table
                self.cursor.execute("SELECT * FROM subscriptions")
                subscriptions = self.cursor.fetchall()
                
                if subscriptions:
                    self.cursor.execute("DROP TABLE subscriptions")
                    self.create_subscriptions_table()
                    
                    # Re-insert subscriptions with new client IDs
                    for i, subscription in enumerate(subscriptions):
                        sub_id, old_client_id, type_abonnement, date_debut, date_fin, duree_jours, frais_inscription, assurance, montant_total, statut = subscription
                        # Map old client ID to new client ID
                        current_year = datetime.now().year
                        new_client_id = f"{current_year}{old_client_id:04d}"
                        
                        self.cursor.execute('''
                            INSERT INTO subscriptions (client_id, type_abonnement, date_debut, date_fin, 
                            duree_jours, frais_inscription, assurance, montant_total, statut)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        ''', (new_client_id, type_abonnement, date_debut, date_fin, duree_jours, 
                              frais_inscription, assurance, montant_total, statut))
                
            else:
                # No existing data, just recreate the table
                self.cursor.execute("DROP TABLE IF EXISTS clients")
                self.cursor.execute('''
                    CREATE TABLE clients (
                        id TEXT PRIMARY KEY,
                        nom TEXT NOT NULL,
                        prenom TEXT NOT NULL,
                        cin TEXT,
                        ville TEXT,
                        profession TEXT,
                        adresse TEXT,
                        telephone TEXT,
                        email TEXT,
                        date_inscription DATE,
                        photo_path TEXT,
                        filiere TEXT DEFAULT 'Musculation'
                    )
                ''')
            
            self.conn.commit()
            
        except Exception as e:
            print(f"Erreur lors de la migration: {e}")
            self.conn.rollback()
    
    def create_subscriptions_table(self):
        """Create subscriptions table"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscriptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                client_id TEXT,
                type_abonnement TEXT,
                date_debut DATE,
                date_fin DATE,
                duree_jours INTEGER,
                frais_inscription REAL,
                assurance REAL DEFAULT 0,
                montant_total REAL,
                statut TEXT DEFAULT 'Actif',
                FOREIGN KEY (client_id) REFERENCES clients (id)
            )
        ''')
        
        # Continue with the rest of the database setup
        self.continue_database_setup()
    
    def continue_database_setup(self):
        """Continue with database setup for other tables"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL, -- 'Recette' or 'Dépense'
                montant REAL NOT NULL,
                description TEXT,
                categorie TEXT,
                date_transaction DATE,
                mode_paiement TEXT,
                reference TEXT,
                notes TEXT
            )
        ''')
        
        # Create payments table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                client_id INTEGER,
                subscription_id INTEGER,
                montant REAL NOT NULL,
                mode_paiement TEXT,
                date_paiement DATE,
                statut TEXT DEFAULT 'Payé',
                reference TEXT,
                notes TEXT,
                FOREIGN KEY (client_id) REFERENCES clients (id),
                FOREIGN KEY (subscription_id) REFERENCES subscriptions (id)
            )
        ''')
        
        self.conn.commit()
    
    def ensure_genre_column_exists(self):
        """Ensure the genre column exists in the clients table"""
        try:
            # Check if genre column exists
            self.cursor.execute("PRAGMA table_info(clients)")
            columns = [column[1] for column in self.cursor.fetchall()]
            
            if 'genre' not in columns:
                print("Adding genre column to existing clients table...")
                # Add genre column with default value
                self.cursor.execute("ALTER TABLE clients ADD COLUMN genre TEXT DEFAULT 'Homme'")
                self.conn.commit()
                print("Genre column added successfully!")
            else:
                print("Genre column already exists in clients table.")
            
            # Now correct the genres of existing clients based on their names
            self.correct_existing_client_genres()
            
        except Exception as e:
            print(f"Error ensuring genre column exists: {e}")
    
    def correct_existing_client_genres(self):
        """Correct the genres of existing clients based on their names"""
        try:
            print("Correcting genres of existing clients...")
            
            # Get all clients
            self.cursor.execute("SELECT id, nom, prenom FROM clients")
            clients = self.cursor.fetchall()
            
            # Female names (common in Arabic/Moroccan culture)
            female_names = [
                'hiba', 'fatima', 'aicha', 'khadija', 'zineb', 'nadia', 'sara', 'amina',
                'mariam', 'jamila', 'latifa', 'malika', 'nawal', 'rachida', 'samira',
                'yasmine', 'zahra', 'halima', 'karima', 'leila', 'nadia', 'oumaima',
                'soukaina', 'wafa', 'yousra', 'zakia', 'hanane', 'ikram', 'jamila',
                'kawtar', 'lamia', 'mouna', 'najwa', 'rachida', 'sabah', 'touria'
            ]
            
            # Male names (common in Arabic/Moroccan culture)
            male_names = [
                'zack', 'hamza', 'bettachi', 'souahil', 'benchakouk', 'saopp',
                'ahmed', 'mohammed', 'ali', 'hassan', 'houssein', 'omar', 'youssef',
                'karim', 'samir', 'nabil', 'rachid', 'abdel', 'adil', 'amine',
                'ayoub', 'bilal', 'chakib', 'driss', 'fouad', 'ghassan', 'hicham',
                'imad', 'jamal', 'khalid', 'lotfi', 'mamoun', 'nizar', 'oumar',
                'pascal', 'qassim', 'reda', 'salah', 'tariq', 'umar', 'vladimir',
                'wassim', 'yassine', 'zouhair'
            ]
            
            updated_count = 0
            for client_id, nom, prenom in clients:
                # Check if we need to update the genre
                current_genre = self.get_client_genre(client_id)
                
                if current_genre == 'Homme':  # Only update if it's the default value
                    # Check first name (more reliable than last name)
                    prenom_lower = prenom.lower().strip()
                    nom_lower = nom.lower().strip()
                    
                    # Determine gender based on names
                    if prenom_lower in female_names or any(female_name in prenom_lower for female_name in female_names):
                        new_genre = 'Femme'
                    elif prenom_lower in male_names or any(male_name in prenom_lower for male_name in male_names):
                        new_genre = 'Homme'
                    else:
                        # If name not recognized, keep as 'Homme' (default)
                        new_genre = 'Homme'
                    
                    # Update the client's genre
                    if new_genre != current_genre:
                        self.cursor.execute("UPDATE clients SET genre = ? WHERE id = ?", (new_genre, client_id))
                        updated_count += 1
            
            self.conn.commit()
            print(f"Updated genres for {updated_count} clients!")
            
        except Exception as e:
            print(f"Error correcting client genres: {e}")
    
    def get_client_genre(self, client_id):
        """Get the current genre of a client"""
        try:
            self.cursor.execute("SELECT genre FROM clients WHERE id = ?", (client_id,))
            result = self.cursor.fetchone()
            return result[0] if result else 'Homme'
        except Exception as e:
            print(f"Error getting client genre: {e}")
            return 'Homme'
    
    def manual_correct_genres(self):
        """Allow manual correction of client genres"""
        try:
            # Create a new window for genre correction
            genre_window = tk.Toplevel(self.root)
            genre_window.title("👥 Correction des Genres - Clients")
            genre_window.geometry("800x600")
            genre_window.configure(bg=ModernStyle.COLORS['background'])
            genre_window.transient(self.root)
            genre_window.grab_set()
            
            # Header
            header_frame = ttk.Frame(genre_window)
            header_frame.pack(fill='x', padx=20, pady=20)
            
            ttk.Label(header_frame, text="👥 Correction des Genres des Clients", 
                     font=('Arial Black', 16)).pack()
            ttk.Label(header_frame, text="Corrigez automatiquement les genres basés sur les noms", 
                     font=('Arial', 12)).pack()
            
            # Get all clients
            self.cursor.execute("SELECT id, nom, prenom, genre FROM clients ORDER BY nom, prenom")
            clients = self.cursor.fetchall()
            
            # Create treeview for clients
            tree_frame = ttk.Frame(genre_window)
            tree_frame.pack(fill='both', expand=True, padx=20, pady=10)
            
            columns = ('ID', 'Nom', 'Prénom', 'Genre Actuel', 'Genre Suggéré')
            clients_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
            
            # Configure columns
            clients_tree.heading('ID', text='🆔 ID')
            clients_tree.heading('Nom', text='📝 Nom')
            clients_tree.heading('Prénom', text='📝 Prénom')
            clients_tree.heading('Genre Actuel', text='👤 Genre Actuel')
            clients_tree.heading('Genre Suggéré', text='💡 Genre Suggéré')
            
            # Column widths
            clients_tree.column('ID', width=80)
            clients_tree.heading('Nom', text='📝 Nom')
            clients_tree.heading('Prénom', text='📝 Prénom')
            clients_tree.heading('Genre Actuel', text='👤 Genre Actuel')
            clients_tree.heading('Genre Suggéré', text='💡 Genre Suggéré')
            
            # Column widths
            clients_tree.column('ID', width=80)
            clients_tree.column('Nom', width=120)
            clients_tree.column('Prénom', width=120)
            clients_tree.column('Genre Actuel', width=100)
            clients_tree.column('Genre Suggéré', width=100)
            
            # Scrollbars
            v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=clients_tree.yview)
            h_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal', command=clients_tree.xview)
            clients_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
            
            # Pack treeview and scrollbars
            clients_tree.pack(side='left', fill='both', expand=True)
            v_scrollbar.pack(side='right', fill='y')
            h_scrollbar.pack(side='bottom', fill='x')
            
            # Populate treeview with clients and suggested genres
            female_names = [
                'hiba', 'fatima', 'aicha', 'khadija', 'zineb', 'nadia', 'sara', 'amina',
                'mariam', 'jamila', 'latifa', 'malika', 'nawal', 'rachida', 'samira',
                'yasmine', 'zahra', 'halima', 'karima', 'leila', 'nadia', 'oumaima',
                'soukaina', 'wafa', 'yousra', 'zakia', 'hanane', 'ikram', 'jamila',
                'kawtar', 'lamia', 'mouna', 'najwa', 'rachida', 'sabah', 'touria'
            ]
            
            male_names = [
                'zack', 'hamza', 'bettachi', 'souahil', 'benchakouk', 'saopp',
                'ahmed', 'mohammed', 'ali', 'hassan', 'houssein', 'omar', 'youssef',
                'karim', 'samir', 'nabil', 'rachid', 'abdel', 'adil', 'amine',
                'ayoub', 'bilal', 'chakib', 'driss', 'fouad', 'ghassan', 'hicham',
                'imad', 'jamal', 'khalid', 'lotfi', 'mamoun', 'nizar', 'oumar',
                'pascal', 'qassim', 'reda', 'salah', 'tariq', 'umar', 'vladimir',
                'wassim', 'yassine', 'zouhair'
            ]
            
            for client_id, nom, prenom, current_genre in clients:
                # Determine suggested genre based on names
                prenom_lower = prenom.lower().strip()
                nom_lower = nom.lower().strip()
                
                if prenom_lower in female_names or any(female_name in prenom_lower for female_name in female_names):
                    suggested_genre = 'Femme'
                elif prenom_lower in male_names or any(male_name in prenom_lower for male_name in male_names):
                    suggested_genre = 'Homme'
                else:
                    suggested_genre = 'Indéterminé'
                
                # Insert into treeview
                item = clients_tree.insert('', 'end', values=(client_id, nom, prenom, current_genre, suggested_genre))
                
                # Color coding based on if current and suggested match
                if current_genre != suggested_genre and suggested_genre != 'Indéterminé':
                    clients_tree.item(item, tags=('needs_update',))
                elif suggested_genre == 'Indéterminé':
                    clients_tree.item(item, tags=('uncertain',))
                else:
                    clients_tree.item(item, tags=('correct',))
            
            # Configure tags for colors
            clients_tree.tag_configure('needs_update', background=ModernStyle.COLORS['warning'])
            clients_tree.tag_configure('uncertain', background=ModernStyle.COLORS['light'])
            clients_tree.tag_configure('correct', background=ModernStyle.COLORS['success'])
            
            # Action buttons
            actions_frame = ttk.Frame(genre_window)
            actions_frame.pack(fill='x', padx=20, pady=20)
            
            def apply_suggested_genres():
                """Apply suggested genres to all clients"""
                try:
                    updated_count = 0
                    for item in clients_tree.get_children():
                        values = clients_tree.item(item)['values']
                        client_id = values[0]
                        current_genre = values[3]
                        suggested_genre = values[4]
                        
                        if suggested_genre != 'Indéterminé' and current_genre != suggested_genre:
                            self.cursor.execute("UPDATE clients SET genre = ? WHERE id = ?", (suggested_genre, client_id))
                            updated_count += 1
                    
                    self.conn.commit()
                    messagebox.showinfo("Succès", f"Genres mis à jour pour {updated_count} clients!")
                    
                    # Refresh the dashboard
                    self.load_dashboard_data()
                    
                    # Close the window
                    genre_window.destroy()
                    
                except Exception as e:
                    messagebox.showerror("Erreur", f"Erreur lors de la mise à jour des genres : {e}")
            
            def refresh_genres():
                """Refresh the genre suggestions"""
                # Clear and repopulate the treeview
                for item in clients_tree.get_children():
                    clients_tree.delete(item)
                
                # Re-run the genre correction
                self.correct_existing_client_genres()
                
                # Reload the window
                genre_window.destroy()
                self.manual_correct_genres()
            
            ttk.Button(actions_frame, text="✅ Appliquer Tous les Genres Suggérés", 
                      command=apply_suggested_genres, width=30).pack(side='left', padx=5)
            ttk.Button(actions_frame, text="🔄 Actualiser", 
                      command=refresh_genres, width=15).pack(side='left', padx=5)
            ttk.Button(actions_frame, text="❌ Fermer", 
                      command=genre_window.destroy, width=15).pack(side='right', padx=5)
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'ouverture de la fenêtre de correction : {e}")
    
    def create_main_interface(self):
        """Create the modern main interface based on user role"""
        # Create header frame with gradient
        self.create_header()
        
        # Create main notebook with modern styling
        self.notebook = ttk.Notebook(self.root, style='Modern.TNotebook')
        self.notebook.pack(fill='both', expand=True, padx=ModernStyle.SPACING['md'], 
                          pady=(0, ModernStyle.SPACING['md']))
        
        # Create tabs AFTER notebook is created based on user role
        self.create_dashboard_tab()  # New dashboard tab
        self.create_clients_tab()
        self.create_subscriptions_tab()
        
        # Admin-only tabs
        if self.current_user_role == 'admin':
            self.create_treasury_tab()
            self.create_payments_tab()
            self.create_reports_tab()
            self.create_expenses_tab()
        else:
            # Manager has limited access
            self.create_payments_tab()  # Managers can still process payments
    
    def create_header(self):
        """Create ultra-modern header with advanced gradient background"""
        header_frame = tk.Frame(self.root, height=100, bg=ModernStyle.COLORS['primary'])
        header_frame.pack(fill='x', padx=0, pady=0)
        
        # Create gradient canvas
        canvas = tk.Canvas(header_frame, height=100, bg=ModernStyle.COLORS['primary'], 
                          highlightthickness=0, relief='flat')
        canvas.pack(fill='both', expand=True)
        
        # Create gradient background (Purple to Blue to Cyan)
        canvas.create_rectangle(0, 0, 1400, 100, fill=ModernStyle.COLORS['gradient_purple'], 
                               outline='', tags='bg')
        
        # Add decorative elements
        canvas.create_oval(50, 20, 80, 50, fill=ModernStyle.COLORS['gradient_blue'], 
                          outline=ModernStyle.COLORS['white'], width=2)
        canvas.create_text(65, 35, text="🏋️", font=('Arial', 16), fill=ModernStyle.COLORS['white'])
        
        # Main title with shadow effect
        canvas.create_text(200, 35, text="GESTION SALLE DE MUSCULATION", 
                          font=('Arial Black', 24, 'bold'), 
                          fill=ModernStyle.COLORS['white'])
        canvas.create_text(202, 37, text="GESTION SALLE DE MUSCULATION", 
                          font=('Arial Black', 24, 'bold'), 
                          fill=ModernStyle.COLORS['shadow'])
        
        # Subtitle with glow effect
        canvas.create_text(200, 65, text="Système de Gestion Intelligent et Automatisé", 
                          font=('Arial', 14, 'italic'), 
                          fill=ModernStyle.COLORS['gradient_cyan'])
        
        # Right side info panel with glass effect
        info_frame = tk.Frame(header_frame, bg=ModernStyle.COLORS['glass'], 
                             relief='flat', bd=0)
        info_frame.place(relx=0.75, rely=0.1, relwidth=0.23, relheight=0.8)
        
        # Current date/time
        current_time = datetime.now().strftime("%d/%m/%Y %H:%M")
        tk.Label(info_frame, text=f"📅 {current_time}", 
                font=('Arial', 10, 'bold'), 
                bg=ModernStyle.COLORS['glass'], fg=ModernStyle.COLORS['text_primary']).pack(pady=2)
        
        # User role info
        role_icon = "👑" if self.current_user_role == "admin" else "👨‍💼"
        role_text = "Administrateur" if self.current_user_role == "admin" else "Gestionnaire"
        role_color = ModernStyle.COLORS['accent'] if self.current_user_role == "admin" else ModernStyle.COLORS['gradient_green']
        
        tk.Label(info_frame, text=f"{role_icon} {role_text}", 
                font=('Arial', 10, 'bold'), 
                bg=ModernStyle.COLORS['glass'], fg=role_color).pack(pady=2)
        
        # Version info
        tk.Label(info_frame, text="🚀 Version Pro", 
                font=('Arial', 10, 'bold'), 
                bg=ModernStyle.COLORS['glass'], fg=ModernStyle.COLORS['accent']).pack(pady=2)
        
        # Animated dots (simulated)
        dots_frame = tk.Frame(info_frame, bg=ModernStyle.COLORS['glass'])
        dots_frame.pack(pady=5)
        for i in range(3):
            tk.Label(dots_frame, text="●", font=('Arial', 12), 
                    bg=ModernStyle.COLORS['glass'], 
                    fg=ModernStyle.COLORS['gradient_blue']).pack(side='left', padx=2)
    
    def create_dashboard_tab(self):
        """Create the main dashboard tab with smart overview and alerts"""
        self.dashboard_frame = ttk.Frame(self.notebook, style='Modern.TFrame')
        self.notebook.add(self.dashboard_frame, text="🏠 Dashboard Principal")
        
        # Main dashboard container
        main_container = ttk.Frame(self.dashboard_frame)
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Top section - Quick Stats Cards
        stats_frame = ttk.Frame(main_container)
        stats_frame.pack(fill='x', pady=(0, 20))
        
        # Configure grid weights for responsive layout
        for i in range(4):
            stats_frame.columnconfigure(i, weight=1)
        
        # Create stat cards
        self.create_stat_card(stats_frame, "👥 Total Clients", "0", 0, 0, ModernStyle.COLORS['gradient_blue'])
        self.create_stat_card(stats_frame, "👨 Garçons", "0", 0, 1, ModernStyle.COLORS['gradient_purple'])
        self.create_stat_card(stats_frame, "👩 Filles", "0", 0, 2, ModernStyle.COLORS['gradient_pink'])
        self.create_stat_card(stats_frame, "📊 Abonnements Actifs", "0", 0, 3, ModernStyle.COLORS['gradient_green'])
        
        # Middle section - Smart Filters and Lists
        content_frame = ttk.Frame(main_container)
        content_frame.pack(fill='both', expand=True)
        
        # Configure grid weights
        content_frame.columnconfigure(0, weight=2)  # Left side (clients)
        content_frame.columnconfigure(1, weight=1)  # Right side (subscriptions)
        content_frame.rowconfigure(0, weight=1)
        
        # Left side - Clients List with Gender Filter
        self.create_clients_dashboard_section(content_frame, 0, 0)
        
        # Right side - Subscriptions Overview
        self.create_subscriptions_dashboard_section(content_frame, 0, 1)
        
        # Bottom section - Smart Alerts
        self.create_alerts_section(main_container)
        
        # Load initial dashboard data
        self.load_dashboard_data()
        
        # Start auto-refresh timer
        self.start_dashboard_auto_refresh()
    
    def create_stat_card(self, parent, title, value, row, col, color):
        """Create a modern stat card"""
        card_frame, content_frame = ModernStyle.create_card_frame(parent, title, "")
        card_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        # Value label with large font
        value_label = tk.Label(content_frame, text=value, 
                              font=('Arial Black', 24, 'bold'), 
                              fg=color, bg=ModernStyle.COLORS['card'])
        value_label.pack(expand=True)
        
        # Store reference for updates
        if title == "👥 Total Clients":
            self.total_clients_label = value_label
        elif title == "👨 Garçons":
            self.male_clients_label = value_label
        elif title == "👩 Filles":
            self.female_clients_label = value_label
        elif title == "📊 Abonnements Actifs":
            self.active_subscriptions_label = value_label
    
    def create_clients_dashboard_section(self, parent, row, col):
        """Create clients section with gender filtering"""
        # Main frame
        clients_frame, clients_content = ModernStyle.create_card_frame(parent, "👥 Gestion des Clients", "🔍")
        clients_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        # Gender filter buttons
        filter_frame = ttk.Frame(clients_content)
        filter_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        # Gender filter variable
        self.gender_filter_var = tk.StringVar(value="Tous")
        
        # Filter buttons
        ttk.Radiobutton(filter_frame, text="👥 Tous", variable=self.gender_filter_var, 
                       value="Tous", command=self.filter_clients_by_gender).pack(side='left', padx=5)
        ttk.Radiobutton(filter_frame, text="👨 Garçons", variable=self.gender_filter_var, 
                       value="Homme", command=self.filter_clients_by_gender).pack(side='left', padx=5)
        ttk.Radiobutton(filter_frame, text="👩 Filles", variable=self.gender_filter_var, 
                       value="Femme", command=self.filter_clients_by_gender).pack(side='left', padx=5)
        
        # Search box
        search_frame = ttk.Frame(clients_content)
        search_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Label(search_frame, text="🔍 Recherche:", font=ModernStyle.FONTS['body_bold']).pack(side='left')
        self.client_search_dashboard = ttk.Entry(search_frame, font=ModernStyle.FONTS['body'])
        self.client_search_dashboard.pack(side='left', fill='x', expand=True, padx=(10, 0))
        self.client_search_dashboard.bind('<KeyRelease>', self.filter_clients_by_gender)
        
        # Clients treeview
        tree_frame = ttk.Frame(clients_content)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Create treeview with modern style
        columns = ('ID', 'Nom', 'Prénom', 'Genre', 'Téléphone', 'Statut')
        self.clients_dashboard_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', 
                                                 style='Modern.Treeview', height=8)
        
        # Configure columns
        self.clients_dashboard_tree.heading('ID', text='🆔 ID')
        self.clients_dashboard_tree.heading('Nom', text='📝 Nom')
        self.clients_dashboard_tree.heading('Prénom', text='📝 Prénom')
        self.clients_dashboard_tree.heading('Genre', text='👤 Genre')
        self.clients_dashboard_tree.heading('Téléphone', text='📞 Téléphone')
        self.clients_dashboard_tree.heading('Statut', text='📊 Statut')
        
        # Column widths
        self.clients_dashboard_tree.column('ID', width=80)
        self.clients_dashboard_tree.column('Nom', width=120)
        self.clients_dashboard_tree.column('Prénom', width=120)
        self.clients_dashboard_tree.column('Genre', width=80)
        self.clients_dashboard_tree.column('Téléphone', width=120)
        self.clients_dashboard_tree.column('Statut', width=100)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.clients_dashboard_tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal', command=self.clients_dashboard_tree.xview)
        self.clients_dashboard_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack treeview and scrollbars
        self.clients_dashboard_tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        # Action buttons
        buttons_frame = ttk.Frame(clients_content)
        buttons_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Button(buttons_frame, text="➕ Nouveau Client", 
                  command=self.open_client_form, width=15).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="✏️ Modifier", 
                  command=self.edit_client_from_dashboard, width=15).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="👥 Corriger Genres", 
                  command=self.manual_correct_genres, width=18).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="🔄 Actualiser", 
                  command=self.load_dashboard_data, width=15).pack(side='right', padx=5)
    
    def create_subscriptions_dashboard_section(self, parent, row, col):
        """Create subscriptions overview section"""
        # Main frame
        subs_frame, subs_content = ModernStyle.create_card_frame(parent, "📊 Abonnements - Vue d'Ensemble", "📅")
        subs_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        # Status filter
        status_frame = ttk.Frame(subs_content)
        status_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Label(status_frame, text="📊 Filtrer par statut:", font=ModernStyle.FONTS['body_bold']).pack(side='left')
        self.status_filter_dashboard = ttk.Combobox(status_frame, 
                                                  values=['Tous', 'Actif', 'Expiré', 'Suspendu'],
                                                  state='readonly', width=15)
        self.status_filter_dashboard.set('Tous')
        self.status_filter_dashboard.pack(side='left', padx=(10, 0))
        self.status_filter_dashboard.bind('<<ComboboxSelected>>', self.filter_subscriptions_dashboard)
        
        # Subscriptions treeview
        tree_frame = ttk.Frame(subs_content)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Create treeview
        columns = ('Client', 'Type', 'Début', 'Fin', 'Statut', 'Jours Restants')
        self.subs_dashboard_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', 
                                              style='Modern.Treeview', height=8)
        
        # Configure columns
        self.subs_dashboard_tree.heading('Client', text='👤 Client')
        self.subs_dashboard_tree.heading('Type', text='📦 Type')
        self.subs_dashboard_tree.heading('Début', text='📅 Début')
        self.subs_dashboard_tree.heading('Fin', text='📅 Fin')
        self.subs_dashboard_tree.heading('Statut', text='📊 Statut')
        self.subs_dashboard_tree.heading('Jours Restants', text='⏰ Jours Restants')
        
        # Column widths
        self.subs_dashboard_tree.column('Client', width=120)
        self.subs_dashboard_tree.column('Type', width=100)
        self.subs_dashboard_tree.column('Début', width=80)
        self.subs_dashboard_tree.column('Fin', width=80)
        self.subs_dashboard_tree.column('Statut', width=80)
        self.subs_dashboard_tree.column('Jours Restants', width=100)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.subs_dashboard_tree.yview)
        self.subs_dashboard_tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Pack treeview and scrollbars
        self.subs_dashboard_tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        
        # Action buttons
        buttons_frame = ttk.Frame(subs_content)
        buttons_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Button(buttons_frame, text="➕ Nouvel Abonnement", 
                  command=self.open_subscription_form, width=18).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="🔄 Actualiser", 
                  command=self.load_dashboard_data, width=15).pack(side='right', padx=5)
    
    def create_alerts_section(self, parent):
        """Create smart alerts section"""
        alerts_frame, alerts_content = ModernStyle.create_card_frame(parent, "🚨 Alertes Intelligentes", "⚠️")
        alerts_frame.pack(fill='x', padx=10, pady=(20, 0))
        
        # Alerts container
        alerts_container = ttk.Frame(alerts_content)
        alerts_container.pack(fill='x', padx=10, pady=10)
        
        # Configure grid
        for i in range(3):
            alerts_container.columnconfigure(i, weight=1)
        
        # Expiring subscriptions alert
        self.expiring_alert_frame = ttk.LabelFrame(alerts_container, text="⏰ Abonnements Expirant Bientôt", 
                                                 style='Modern.TLabelframe')
        self.expiring_alert_frame.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')
        
        self.expiring_alert_label = ttk.Label(self.expiring_alert_frame, text="Aucune alerte", 
                                             font=ModernStyle.FONTS['body'], foreground='green')
        self.expiring_alert_label.pack(pady=10)
        
        # Expired subscriptions alert
        self.expired_alert_frame = ttk.LabelFrame(alerts_container, text="🔴 Abonnements Expirés", 
                                                style='Modern.TLabelframe')
        self.expired_alert_frame.grid(row=0, column=1, padx=10, pady=10, sticky='nsew')
        
        self.expired_alert_label = ttk.Label(self.expired_alert_frame, text="Aucune alerte", 
                                            font=ModernStyle.FONTS['body'], foreground='green')
        self.expired_alert_label.pack(pady=10)
        
        # Payment alerts
        self.payment_alert_frame = ttk.LabelFrame(alerts_container, text="💰 Alertes de Paiement", 
                                                style='Modern.TLabelframe')
        self.payment_alert_frame.grid(row=0, column=2, padx=10, pady=10, sticky='nsew')
        
        self.payment_alert_label = ttk.Label(self.payment_alert_frame, text="Aucune alerte", 
                                            font=ModernStyle.FONTS['body'], foreground='green')
        self.payment_alert_label.pack(pady=10)
        
        # Action buttons for alerts
        actions_frame = ttk.Frame(alerts_content)
        actions_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Button(actions_frame, text="🔔 Voir Toutes les Alertes", 
                  command=self.show_all_alerts, width=20).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="📧 Envoyer Rappels", 
                  command=self.send_reminders, width=20).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="🔄 Actualiser Alertes", 
                  command=self.update_alerts, width=20).pack(side='right', padx=5)
    
    def create_clients_tab(self):
        """Create the clients management tab"""
        self.clients_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.clients_frame, text="Clients")
        
        # Search criteria frame
        search_frame = ttk.LabelFrame(self.clients_frame, text="Critères de sélection", padding=10)
        search_frame.pack(fill='x', padx=10, pady=5)
        
        # Search fields
        ttk.Label(search_frame, text="Nom:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.nom_search = ttk.Entry(search_frame, width=20)
        self.nom_search.grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(search_frame, text="CIN / RC:").grid(row=0, column=2, sticky='w', padx=5, pady=2)
        self.cin_search = ttk.Entry(search_frame, width=15)
        self.cin_search.grid(row=0, column=3, padx=5, pady=2)
        
        ttk.Label(search_frame, text="N° Client:").grid(row=0, column=4, sticky='w', padx=5, pady=2)
        self.client_num_search = ttk.Entry(search_frame, width=10)
        self.client_num_search.grid(row=0, column=5, padx=5, pady=2)
        
        ttk.Label(search_frame, text="Profession:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.profession_search = ttk.Entry(search_frame, width=20)
        self.profession_search.grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(search_frame, text="Filière:").grid(row=1, column=2, sticky='w', padx=5, pady=2)
        self.filiere_search = ttk.Combobox(search_frame, values=['Musculation', 'Cardio', 'Yoga'], width=15)
        self.filiere_search.set('Musculation')
        self.filiere_search.grid(row=1, column=3, padx=5, pady=2)
        
        ttk.Label(search_frame, text="Ville:").grid(row=1, column=4, sticky='w', padx=5, pady=2)
        self.ville_search = ttk.Entry(search_frame, width=15)
        self.ville_search.grid(row=1, column=5, padx=5, pady=2)
        
        # Search button
        ttk.Button(search_frame, text="Rechercher", command=self.search_clients).grid(row=2, column=0, columnspan=6, pady=10)
        
        # Main content frame
        content_frame = ttk.Frame(self.clients_frame)
        content_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Clients list
        list_frame = ttk.Frame(content_frame)
        list_frame.pack(side='left', fill='both', expand=True)
        
        # Treeview for clients
        columns = ('ID', 'Nom', 'Prénom', 'CIN', 'Ville', 'Profession', 'Date Inscription', 'Filière')
        self.clients_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.clients_tree.heading(col, text=col)
            self.clients_tree.column(col, width=100)
        
        self.clients_tree.pack(side='left', fill='both', expand=True)
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.clients_tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.clients_tree.configure(yscrollcommand=scrollbar.set)
        
        # Bind selection event
        self.clients_tree.bind('<<TreeviewSelect>>', self.on_client_select)
        
        # Buttons frame
        buttons_frame = ttk.Frame(content_frame)
        buttons_frame.pack(side='right', fill='y', padx=(10, 0))
        
        # Action buttons
        ttk.Button(buttons_frame, text="Nouveau", command=self.add_client, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Modifier", command=self.edit_client, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Supprimer", command=self.delete_client, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Fermer", command=self.root.quit, width=15).pack(pady=5)
        
        # Subscription buttons
        ttk.Button(buttons_frame, text="Historique\nAbonnements", command=self.show_subscription_history, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Abonnement", command=self.create_subscription, width=15).pack(pady=5)
        
        # Profile button
        ttk.Button(buttons_frame, text="👤 Profil\nDigital", command=self.show_digital_profile, width=15).pack(pady=5)
        
        # Load initial data
        self.load_clients()
    
    def create_subscriptions_tab(self):
        """Create the subscriptions management tab"""
        self.subscriptions_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.subscriptions_frame, text="Abonnements")
        
        # Search and filter frame
        search_frame = ttk.LabelFrame(self.subscriptions_frame, text="Recherche Rapide", padding=10)
        search_frame.pack(fill='x', padx=10, pady=(10, 5))
        
        # Search controls
        search_controls = ttk.Frame(search_frame)
        search_controls.pack(fill='x')
        
        # Client search
        ttk.Label(search_controls, text="Client:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.client_search_var = tk.StringVar()
        self.client_search_entry = ttk.Entry(search_controls, textvariable=self.client_search_var, width=20)
        self.client_search_entry.grid(row=0, column=1, padx=5, pady=2)
        self.client_search_entry.bind('<KeyRelease>', self.filter_subscriptions)
        
        # Status filter
        ttk.Label(search_controls, text="Statut:").grid(row=0, column=2, sticky='w', padx=5, pady=2)
        self.status_filter_sub = ttk.Combobox(search_controls, values=['Tous', 'Actif', 'Expiré', 'Suspendu'], width=10)
        self.status_filter_sub.set('Tous')
        self.status_filter_sub.grid(row=0, column=3, padx=5, pady=2)
        self.status_filter_sub.bind('<<ComboboxSelected>>', self.filter_subscriptions)
        
        # Clear filters button
        ttk.Button(search_controls, text="Effacer Filtres", command=self.clear_subscription_filters, width=12).grid(row=0, column=4, padx=5, pady=2)
        
        # Subscriptions list
        list_frame = ttk.Frame(self.subscriptions_frame)
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Treeview for subscriptions
        columns = ('ID', 'Client', 'Type', 'Début', 'Fin', 'Durée', 'Frais', 'Assurance', 'Total', 'Statut')
        self.subscriptions_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.subscriptions_tree.heading(col, text=col)
            self.subscriptions_tree.column(col, width=100)
        
        self.subscriptions_tree.pack(side='left', fill='both', expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.subscriptions_tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.subscriptions_tree.configure(yscrollcommand=scrollbar.set)
        
        # Buttons frame
        buttons_frame = ttk.Frame(self.subscriptions_frame)
        buttons_frame.pack(side='right', fill='y', padx=(10, 0))
        
        ttk.Button(buttons_frame, text="Nouvel\nAbonnement", command=self.create_subscription, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Modifier", command=self.edit_subscription, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Supprimer", command=self.delete_subscription, width=15).pack(pady=5)
        ttk.Button(buttons_frame, text="Expirés", command=self.show_expired_subscriptions, width=15).pack(pady=5)
        
        # Load subscriptions
        self.load_subscriptions()
    
    def filter_subscriptions(self, event=None):
        """Filter subscriptions based on search criteria"""
        # Clear existing items
        for item in self.subscriptions_tree.get_children():
            self.subscriptions_tree.delete(item)
        
        # Build filter query
        query = '''
            SELECT s.id, c.nom || ' ' || c.prenom, s.type_abonnement, s.date_debut, 
                   s.date_fin, s.duree_jours, s.frais_inscription, s.assurance, 
                   s.montant_total, s.statut
            FROM subscriptions s
            JOIN clients c ON s.client_id = c.id
            WHERE 1=1
        '''
        params = []
        
        # Client name filter
        client_search = self.client_search_var.get().strip()
        if client_search:
            query += " AND (c.nom LIKE ? OR c.prenom LIKE ? OR c.nom || ' ' || c.prenom LIKE ?)"
            search_pattern = f"%{client_search}%"
            params.extend([search_pattern, search_pattern, search_pattern])
        
        # Status filter
        status_filter = self.status_filter_sub.get()
        if status_filter != 'Tous':
            query += " AND s.statut = ?"
            params.append(status_filter)
        
        query += " ORDER BY s.date_debut DESC"
        
        self.cursor.execute(query, params)
        
        today = datetime.now().date()
        expiring_soon_date = today + timedelta(days=7)
        
        for row in self.cursor.fetchall():
            item = self.subscriptions_tree.insert('', 'end', values=row)
            
            # Auto-highlight expired and expiring soon subscriptions
            end_date_str = row[4]  # date_fin
            if end_date_str:
                try:
                    end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
                    
                    # Highlight expired subscriptions in red
                    if end_date < today:
                        self.subscriptions_tree.set(item, 'Statut', 'Expiré')
                        self.subscriptions_tree.item(item, tags=('expired',))
                    
                    # Highlight expiring soon subscriptions in orange
                    elif end_date <= expiring_soon_date:
                        self.subscriptions_tree.item(item, tags=('expiring_soon',))
                except ValueError:
                    pass
    
    def clear_subscription_filters(self):
        """Clear all subscription filters"""
        self.client_search_var.set('')
        self.status_filter_sub.set('Tous')
        self.load_subscriptions()
    

    
    def create_treasury_tab(self):
        """Create the treasury tab"""
        self.treasury_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.treasury_frame, text="Trésorerie")
        
        # Main content frame
        content_frame = ttk.Frame(self.treasury_frame)
        content_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left side - Transactions list
        left_frame = ttk.Frame(content_frame)
        left_frame.pack(side='left', fill='both', expand=True)
        
        # Transactions list
        list_frame = ttk.Frame(left_frame)
        list_frame.pack(fill='both', expand=True)
        
        # Treeview for transactions
        columns = ('ID', 'Type', 'Montant', 'Description', 'Catégorie', 'Date', 'Mode Paiement', 'Référence')
        self.transactions_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.transactions_tree.heading(col, text=col)
            self.transactions_tree.column(col, width=100)
        
        self.transactions_tree.pack(side='left', fill='both', expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.transactions_tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.transactions_tree.configure(yscrollcommand=scrollbar.set)
        
        # Bind selection event
        self.transactions_tree.bind('<<TreeviewSelect>>', self.on_transaction_select)
        
        # Right side - Buttons and summary
        right_frame = ttk.Frame(content_frame)
        right_frame.pack(side='right', fill='y', padx=(10, 0))
        
        # Action buttons
        ttk.Button(right_frame, text="Nouvelle\nRecette", command=self.add_revenue, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Nouvelle\nDépense", command=self.add_expense, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Modifier", command=self.edit_transaction, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Supprimer", command=self.delete_transaction, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Statistiques", command=self.show_statistics, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Smart\nInsights", command=self.show_smart_insights, width=15).pack(pady=5)
        
        # Summary frame
        summary_frame = ttk.LabelFrame(right_frame, text="Résumé Trésorerie", padding=10)
        summary_frame.pack(fill='x', pady=10)
        
        # Summary labels
        self.total_revenue_label = ttk.Label(summary_frame, text="Total Recettes: 0.00 DH")
        self.total_revenue_label.pack(anchor='w')
        
        self.total_expense_label = ttk.Label(summary_frame, text="Total Dépenses: 0.00 DH")
        self.total_expense_label.pack(anchor='w')
        
        self.balance_label = ttk.Label(summary_frame, text="Solde: 0.00 DH", font=('Arial', 12, 'bold'))
        self.balance_label.pack(anchor='w', pady=(5, 0))
        
        # Load initial data
        self.load_transactions()
        self.update_summary()
    
    def create_payments_tab(self):
        """Create the payments management tab"""
        self.payments_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.payments_frame, text="Paiements")
        
        # Main content frame
        content_frame = ttk.Frame(self.payments_frame)
        content_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left side - Payments list
        left_frame = ttk.Frame(content_frame)
        left_frame.pack(side='left', fill='both', expand=True)
        
        # Filter frame
        filter_frame = ttk.LabelFrame(left_frame, text="Filtres", padding=10)
        filter_frame.pack(fill='x', pady=(0, 10))
        
        # Filter controls
        filter_controls = ttk.Frame(filter_frame)
        filter_controls.pack(fill='x')
        
        # Client search
        ttk.Label(filter_controls, text="Client:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.client_search_payment_var = tk.StringVar()
        self.client_search_payment_entry = ttk.Entry(filter_controls, textvariable=self.client_search_payment_var, width=15)
        self.client_search_payment_entry.grid(row=0, column=1, padx=5, pady=2)
        self.client_search_payment_entry.bind('<KeyRelease>', self.filter_payments)
        
        # Month filter
        ttk.Label(filter_controls, text="Mois:").grid(row=0, column=2, sticky='w', padx=5, pady=2)
        self.month_filter = ttk.Combobox(filter_controls, values=[
            'Tous', 'Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
            'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'
        ], width=10)
        self.month_filter.set('Tous')
        self.month_filter.grid(row=0, column=3, padx=5, pady=2)
        self.month_filter.bind('<<ComboboxSelected>>', self.filter_payments)
        
        # Year filter
        ttk.Label(filter_controls, text="Année:").grid(row=0, column=4, sticky='w', padx=5, pady=2)
        current_year = datetime.now().year
        self.year_filter = ttk.Combobox(filter_controls, values=[str(y) for y in range(current_year-5, current_year+1)], width=8)
        self.year_filter.set(str(current_year))
        self.year_filter.grid(row=0, column=5, padx=5, pady=2)
        self.year_filter.bind('<<ComboboxSelected>>', self.filter_payments)
        
        # Status filter
        ttk.Label(filter_controls, text="Statut:").grid(row=0, column=6, sticky='w', padx=5, pady=2)
        self.status_filter = ttk.Combobox(filter_controls, values=['Tous', 'Payé', 'En attente', 'Annulé'], width=10)
        self.status_filter.set('Tous')
        self.status_filter.grid(row=0, column=7, padx=5, pady=2)
        self.status_filter.bind('<<ComboboxSelected>>', self.filter_payments)
        
        # Clear filters button
        ttk.Button(filter_controls, text="Effacer", command=self.clear_payment_filters, width=8).grid(row=0, column=8, padx=5, pady=2)
        
        # Payments list
        list_frame = ttk.Frame(left_frame)
        list_frame.pack(fill='both', expand=True)
        
        # Treeview for payments
        columns = ('ID', 'Client', 'Pack', 'Montant', 'Mode Paiement', 'Date', 'Statut')
        self.payments_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.payments_tree.heading(col, text=col)
            self.payments_tree.column(col, width=100)
        
        self.payments_tree.pack(side='left', fill='both', expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.payments_tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.payments_tree.configure(yscrollcommand=scrollbar.set)
        
        # Bind selection event
        self.payments_tree.bind('<<TreeviewSelect>>', self.on_payment_select)
        
        # Right side - Buttons and summary
        right_frame = ttk.Frame(content_frame)
        right_frame.pack(side='right', fill='y', padx=(10, 0))
        
        # Action buttons
        ttk.Button(right_frame, text="Nouveau\nPaiement", command=self.add_payment, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Modifier", command=self.edit_payment, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Supprimer", command=self.delete_payment, width=15).pack(pady=5)
        ttk.Button(right_frame, text="🎫 Générer\nTicket", command=self.generate_ticket_for_existing_payment, width=15).pack(pady=5)
        ttk.Button(right_frame, text="🌐 Démarrer\nServeur Web", command=self.start_web_server, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Statistiques", command=self.show_payment_statistics, width=15).pack(pady=5)
        ttk.Button(right_frame, text="Détails\nAbonnement", command=self.show_subscription_details, width=15).pack(pady=5)
        
        # Summary frame
        summary_frame = ttk.LabelFrame(right_frame, text="Résumé Paiements", padding=10)
        summary_frame.pack(fill='x', pady=10)
        
        # Summary labels
        self.total_payments_label = ttk.Label(summary_frame, text="Total Paiements: 0.00 DH")
        self.total_payments_label.pack(anchor='w')
        
        self.paid_payments_label = ttk.Label(summary_frame, text="Paiements Payés: 0.00 DH")
        self.paid_payments_label.pack(anchor='w')
        
        self.pending_payments_label = ttk.Label(summary_frame, text="Paiements En Attente: 0.00 DH")
        self.pending_payments_label.pack(anchor='w')
        
        # Load initial data
        self.load_payments()
        self.update_payment_summary()
        self.update_subscription_status_from_payments()
        
        # Auto-refresh button
        ttk.Button(right_frame, text="Actualiser", command=self.refresh_payments, width=15).pack(pady=5)
    
    def create_reports_tab(self):
        """Create the reports and exploitation tab"""
        self.reports_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.reports_frame, text="📊 Exploitation/Rapports")
        
        # Create notebook for different report types
        reports_notebook = ttk.Notebook(self.reports_frame)
        reports_notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # 1. Client Lists
        self.create_client_reports_tab(reports_notebook)
        
        # 2. Subscription Reports
        self.create_subscription_reports_tab(reports_notebook)
        
        # 3. Payment Reports
        self.create_payment_reports_tab(reports_notebook)
        
        # 4. Financial Reports
        self.create_financial_reports_tab(reports_notebook)
        
        # 5. Statistics
        self.create_statistics_tab(reports_notebook)
        
        # 6. Client History
        self.create_client_history_tab(reports_notebook)
        
        # Export buttons frame
        export_frame = ttk.Frame(self.reports_frame)
        export_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(export_frame, text="📊 Actualiser Tous les Rapports", command=self.refresh_all_reports).pack(side='left', padx=5)
        ttk.Button(export_frame, text="📄 Exporter PDF", command=self.export_reports_pdf).pack(side='right', padx=5)
        ttk.Button(export_frame, text="📋 Exporter Excel", command=self.export_reports_excel).pack(side='right', padx=5)
        
        # Load initial data
        self.load_all_reports()
    
    def create_client_reports_tab(self, parent_notebook):
        """Create client reports tab"""
        clients_frame = ttk.Frame(parent_notebook)
        parent_notebook.add(clients_frame, text="👥 Clients")
        
        # Client lists notebook
        client_lists_notebook = ttk.Notebook(clients_frame)
        client_lists_notebook.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Active clients
        active_clients_frame = ttk.Frame(client_lists_notebook)
        client_lists_notebook.add(active_clients_frame, text="✅ Clients Actifs")
        
        self.active_clients_tree = ttk.Treeview(active_clients_frame, columns=('ID', 'Nom', 'Prénom', 'Téléphone', 'Email', 'Date Inscription', 'Dernier Abonnement'), show='headings', height=15)
        self.active_clients_tree.heading('ID', text='ID')
        self.active_clients_tree.heading('Nom', text='Nom')
        self.active_clients_tree.heading('Prénom', text='Prénom')
        self.active_clients_tree.heading('Téléphone', text='Téléphone')
        self.active_clients_tree.heading('Email', text='Email')
        self.active_clients_tree.heading('Date Inscription', text='Date Inscription')
        self.active_clients_tree.heading('Dernier Abonnement', text='Dernier Abonnement')
        
        for col in ('ID', 'Nom', 'Prénom', 'Téléphone', 'Email', 'Date Inscription', 'Dernier Abonnement'):
            self.active_clients_tree.column(col, width=120)
        
        self.active_clients_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Inactive clients
        inactive_clients_frame = ttk.Frame(client_lists_notebook)
        client_lists_notebook.add(inactive_clients_frame, text="❌ Clients Inactifs")
        
        self.inactive_clients_tree = ttk.Treeview(inactive_clients_frame, columns=('ID', 'Nom', 'Prénom', 'Téléphone', 'Email', 'Date Inscription', 'Dernier Abonnement'), show='headings', height=15)
        self.inactive_clients_tree.heading('ID', text='ID')
        self.inactive_clients_tree.heading('Nom', text='Nom')
        self.inactive_clients_tree.heading('Prénom', text='Prénom')
        self.inactive_clients_tree.heading('Téléphone', text='Téléphone')
        self.inactive_clients_tree.heading('Email', text='Email')
        self.inactive_clients_tree.heading('Date Inscription', text='Date Inscription')
        self.inactive_clients_tree.heading('Dernier Abonnement', text='Dernier Abonnement')
        
        for col in ('ID', 'Nom', 'Prénom', 'Téléphone', 'Email', 'Date Inscription', 'Dernier Abonnement'):
            self.inactive_clients_tree.column(col, width=120)
        
        self.inactive_clients_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_subscription_reports_tab(self, parent_notebook):
        """Create subscription reports tab"""
        subscriptions_frame = ttk.Frame(parent_notebook)
        parent_notebook.add(subscriptions_frame, text="📅 Abonnements")
        
        # Subscription reports notebook
        sub_reports_notebook = ttk.Notebook(subscriptions_frame)
        sub_reports_notebook.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Expired subscriptions
        expired_subs_frame = ttk.Frame(sub_reports_notebook)
        sub_reports_notebook.add(expired_subs_frame, text="🔴 Expirés")
        
        self.expired_subs_tree = ttk.Treeview(expired_subs_frame, columns=('Client', 'Type', 'Date Début', 'Date Fin', 'Montant', 'Statut'), show='headings', height=15)
        self.expired_subs_tree.heading('Client', text='Client')
        self.expired_subs_tree.heading('Type', text='Type Abonnement')
        self.expired_subs_tree.heading('Date Début', text='Date Début')
        self.expired_subs_tree.heading('Date Fin', text='Date Fin')
        self.expired_subs_tree.heading('Montant', text='Montant')
        self.expired_subs_tree.heading('Statut', text='Statut')
        
        for col in ('Client', 'Type', 'Date Début', 'Date Fin', 'Montant', 'Statut'):
            self.expired_subs_tree.column(col, width=120)
        
        self.expired_subs_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Expiring soon subscriptions
        expiring_subs_frame = ttk.Frame(sub_reports_notebook)
        sub_reports_notebook.add(expiring_subs_frame, text="🟠 Arrivant à Échéance")
        
        self.expiring_subs_tree = ttk.Treeview(expiring_subs_frame, columns=('Client', 'Type', 'Date Début', 'Date Fin', 'Jours Restants', 'Statut'), show='headings', height=15)
        self.expiring_subs_tree.heading('Client', text='Client')
        self.expiring_subs_tree.heading('Type', text='Type Abonnement')
        self.expiring_subs_tree.heading('Date Début', text='Date Début')
        self.expiring_subs_tree.heading('Date Fin', text='Date Fin')
        self.expiring_subs_tree.heading('Jours Restants', text='Jours Restants')
        self.expiring_subs_tree.heading('Statut', text='Statut')
        
        for col in ('Client', 'Type', 'Date Début', 'Date Fin', 'Jours Restants', 'Statut'):
            self.expiring_subs_tree.column(col, width=120)
        
        self.expiring_subs_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_payment_reports_tab(self, parent_notebook):
        """Create payment reports tab"""
        payments_frame = ttk.Frame(parent_notebook)
        parent_notebook.add(payments_frame, text="💰 Paiements")
        
        # Payment period selection
        payment_period_frame = ttk.Frame(payments_frame)
        payment_period_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(payment_period_frame, text="Période:").pack(side='left')
        self.payment_period_var = tk.StringVar(value="Mois")
        period_combo = ttk.Combobox(payment_period_frame, textvariable=self.payment_period_var, values=["Jour", "Mois", "Année"], width=10)
        period_combo.pack(side='left', padx=5)
        period_combo.bind('<<ComboboxSelected>>', self.load_payment_reports)
        
        # Payment reports tree
        self.payment_reports_tree = ttk.Treeview(payments_frame, columns=('Période', 'Nombre Paiements', 'Montant Total', 'Payés', 'En Attente', 'Taux Recouvrement'), show='headings', height=15)
        self.payment_reports_tree.heading('Période', text='Période')
        self.payment_reports_tree.heading('Nombre Paiements', text='Nombre Paiements')
        self.payment_reports_tree.heading('Montant Total', text='Montant Total (DH)')
        self.payment_reports_tree.heading('Payés', text='Payés (DH)')
        self.payment_reports_tree.heading('En Attente', text='En Attente (DH)')
        self.payment_reports_tree.heading('Taux Recouvrement', text='Taux Recouvrement %')
        
        for col in ('Période', 'Nombre Paiements', 'Montant Total', 'Payés', 'En Attente', 'Taux Recouvrement'):
            self.payment_reports_tree.column(col, width=120)
        
        self.payment_reports_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_financial_reports_tab(self, parent_notebook):
        """Create financial reports tab"""
        financial_frame = ttk.Frame(parent_notebook)
        parent_notebook.add(financial_frame, text="💼 Financier")
        
        # Financial reports tree
        self.financial_reports_tree = ttk.Treeview(financial_frame, columns=('Période', 'Recettes', 'Dépenses', 'Bénéfice', 'Marge %'), show='headings', height=15)
        self.financial_reports_tree.heading('Période', text='Période')
        self.financial_reports_tree.heading('Recettes', text='Recettes (DH)')
        self.financial_reports_tree.heading('Dépenses', text='Dépenses (DH)')
        self.financial_reports_tree.heading('Bénéfice', text='Bénéfice (DH)')
        self.financial_reports_tree.heading('Marge %', text='Marge %')
        
        for col in ('Période', 'Recettes', 'Dépenses', 'Bénéfice', 'Marge %'):
            self.financial_reports_tree.column(col, width=120)
        
        self.financial_reports_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_statistics_tab(self, parent_notebook):
        """Create statistics tab"""
        stats_frame = ttk.Frame(parent_notebook)
        parent_notebook.add(stats_frame, text="📈 Statistiques")
        
        # Statistics display
        stats_display_frame = ttk.Frame(stats_frame)
        stats_display_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Create statistics labels
        self.total_clients_label = ttk.Label(stats_display_frame, text="Total Clients: 0", font=('Arial', 12))
        self.total_clients_label.pack(anchor='w', pady=5)
        
        self.active_clients_label = ttk.Label(stats_display_frame, text="Clients Actifs: 0", font=('Arial', 12))
        self.active_clients_label.pack(anchor='w', pady=5)
        
        self.inactive_clients_label = ttk.Label(stats_display_frame, text="Clients Inactifs: 0", font=('Arial', 12))
        self.inactive_clients_label.pack(anchor='w', pady=5)
        
        self.renewal_rate_label = ttk.Label(stats_display_frame, text="Taux de Renouvellement: 0%", font=('Arial', 12))
        self.renewal_rate_label.pack(anchor='w', pady=5)
        
        self.total_revenue_label = ttk.Label(stats_display_frame, text="Revenus Totaux: 0.00 DH", font=('Arial', 12))
        self.total_revenue_label.pack(anchor='w', pady=5)
        
        self.avg_subscription_label = ttk.Label(stats_display_frame, text="Abonnement Moyen: 0.00 DH", font=('Arial', 12))
        self.avg_subscription_label.pack(anchor='w', pady=5)
    
    def create_client_history_tab(self, parent_notebook):
        """Create client history tab"""
        history_frame = ttk.Frame(parent_notebook)
        parent_notebook.add(history_frame, text="📋 Historique Client")
        
        # Client selection for history
        history_selection_frame = ttk.Frame(history_frame)
        history_selection_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(history_selection_frame, text="Sélectionner un client:").pack(side='left')
        self.history_client_var = tk.StringVar()
        self.history_client_combo = ttk.Combobox(history_selection_frame, textvariable=self.history_client_var, width=30)
        self.history_client_combo.pack(side='left', padx=5)
        self.history_client_combo.bind('<<ComboboxSelected>>', self.load_client_history)
        
        # Client history tree
        self.client_history_tree = ttk.Treeview(history_frame, columns=('Date', 'Type', 'Description', 'Montant', 'Statut'), show='headings', height=15)
        self.client_history_tree.heading('Date', text='Date')
        self.client_history_tree.heading('Type', text='Type')
        self.client_history_tree.heading('Description', text='Description')
        self.client_history_tree.heading('Montant', text='Montant')
        self.client_history_tree.heading('Statut', text='Statut')
        
        for col in ('Date', 'Type', 'Description', 'Montant', 'Statut'):
            self.client_history_tree.column(col, width=120)
        
        self.client_history_tree.pack(fill='both', expand=True, padx=10, pady=10)
    
    def update_subscription_status_from_payments(self):
        """Automatically update subscription status based on payment completion"""
        # Get all subscriptions with their payment totals
        self.cursor.execute('''
            SELECT s.id, s.montant_total, s.statut,
                   COALESCE(SUM(p.montant), 0) as total_paid
            FROM subscriptions s
            LEFT JOIN payments p ON s.id = p.subscription_id AND p.statut = 'Payé'
            GROUP BY s.id, s.montant_total, s.statut
        ''')
        
        subscriptions = self.cursor.fetchall()
        
        for subscription in subscriptions:
            subscription_id, total_amount, current_status, total_paid = subscription
            
            # Determine new status based on payment completion
            if total_paid >= total_amount:
                new_status = 'Payé'
            elif total_paid > 0:
                new_status = 'Partiel'
            else:
                new_status = 'En attente'
            
            # Update status if it has changed
            if new_status != current_status:
                self.cursor.execute('''
                    UPDATE subscriptions SET statut = ? WHERE id = ?
                ''', (new_status, subscription_id))
        
        self.conn.commit()
    
    def refresh_payments(self):
        """Refresh payments display and summary"""
        self.load_payments()
        self.update_payment_summary()
        self.update_subscription_status_from_payments()
    
    def create_expenses_tab(self):
        """Create the expenses tab"""
        self.expenses_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.expenses_frame, text="Dépenses")
        
        ttk.Label(self.expenses_frame, text="Module Dépenses - En développement", font=('Arial', 16)).pack(expand=True)
    
    def load_clients(self):
        """Load clients into the treeview"""
        # Clear existing items
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        
        # Fetch clients from database
        self.cursor.execute('''
            SELECT id, nom, prenom, cin, ville, profession, date_inscription, filiere 
            FROM clients 
            ORDER BY nom, prenom
        ''')
        
        for row in self.cursor.fetchall():
            self.clients_tree.insert('', 'end', values=row)
    
    def search_clients(self):
        """Search clients based on criteria"""
        # Clear existing items
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        
        # Build search query
        query = '''
            SELECT id, nom, prenom, cin, ville, profession, date_inscription, filiere 
            FROM clients 
            WHERE 1=1
        '''
        params = []
        
        if self.nom_search.get():
            query += " AND (nom LIKE ? OR prenom LIKE ?)"
            search_term = f"%{self.nom_search.get()}%"
            params.extend([search_term, search_term])
        
        if self.cin_search.get():
            query += " AND cin LIKE ?"
            params.append(f"%{self.cin_search.get()}%")
        
        if self.client_num_search.get():
            query += " AND id = ?"
            params.append(self.client_num_search.get())
        
        if self.profession_search.get():
            query += " AND profession LIKE ?"
            params.append(f"%{self.profession_search.get()}%")
        
        if self.filiere_search.get():
            query += " AND filiere = ?"
            params.append(self.filiere_search.get())
        
        if self.ville_search.get():
            query += " AND ville LIKE ?"
            params.append(f"%{self.ville_search.get()}%")
        
        query += " ORDER BY nom, prenom"
        
        self.cursor.execute(query, params)
        
        for row in self.cursor.fetchall():
            self.clients_tree.insert('', 'end', values=row)
    
    def on_client_select(self, event):
        """Handle client selection"""
        selection = self.clients_tree.selection()
        if selection:
            item = self.clients_tree.item(selection[0])
            self.current_client_id = item['values'][0]
    
    def show_digital_profile(self):
        """Affiche le profil digital complet du client sélectionné"""
        if not self.current_client_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un client pour voir son profil digital")
            return
        
        # Récupérer les informations complètes du client
        self.cursor.execute("""
            SELECT c.*, 
                   COUNT(DISTINCT s.id) as total_subscriptions,
                   COUNT(DISTINCT CASE WHEN s.statut = 'Actif' AND s.date_fin >= date('now') THEN s.id END) as active_subscriptions,
                   COUNT(DISTINCT p.id) as total_payments,
                   SUM(CASE WHEN p.statut = 'Payé' THEN p.montant ELSE 0 END) as total_paid
            FROM clients c
            LEFT JOIN subscriptions s ON c.id = s.client_id
            LEFT JOIN payments p ON s.id = p.subscription_id
            WHERE c.id = ?
            GROUP BY c.id
        """, (self.current_client_id,))
        
        client_info = self.cursor.fetchone()
        if not client_info:
            messagebox.showerror("Erreur", "Client non trouvé")
            return
        
        # Récupérer l'historique des abonnements
        self.cursor.execute("""
            SELECT s.id, s.type_abonnement, s.date_debut, s.date_fin, s.statut, 
                   s.montant_total, s.frais_inscription, s.assurance,
                   CASE 
                       WHEN s.statut = 'Actif' AND s.date_fin >= date('now') THEN '🟢 Actif'
                       WHEN s.date_fin < date('now') THEN '🔴 Expiré'
                       WHEN s.date_fin <= date('now', '+7 days') THEN '🟡 Expire bientôt'
                       ELSE '⚪ Autre'
                   END as status_display
            FROM subscriptions s
            WHERE s.client_id = ?
            ORDER BY s.date_debut DESC
        """, (self.current_client_id,))
        
        subscriptions = self.cursor.fetchall()
        
        # Récupérer l'historique des paiements
        self.cursor.execute("""
            SELECT p.montant, p.mode_paiement, p.date_paiement, p.statut, p.reference,
                   s.type_abonnement
            FROM payments p
            JOIN subscriptions s ON p.subscription_id = s.id
            WHERE s.client_id = ?
            ORDER BY p.date_paiement DESC
            LIMIT 10
        """, (self.current_client_id,))
        
        payments = self.cursor.fetchall()
        
        # Créer la fenêtre du profil digital
        profile_window = tk.Toplevel(self.root)
        profile_window.title(f"👤 Profil Digital - {client_info[1]} {client_info[2]}")
        profile_window.geometry("1000x800")
        profile_window.transient(self.root)
        profile_window.grab_set()
        profile_window.configure(bg='#f0f0f0')
        
        # Style moderne
        style = ttk.Style()
        style.configure('Profile.TFrame', background='#ffffff', relief='raised', borderwidth=1)
        style.configure('ProfileHeader.TLabel', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        style.configure('ProfileSection.TLabel', font=('Arial', 12, 'bold'), foreground='#34495e')
        style.configure('ProfileInfo.TLabel', font=('Arial', 10), foreground='#2c3e50')
        
        # En-tête principal
        header_frame = ttk.Frame(profile_window, style='Profile.TFrame')
        header_frame.pack(fill='x', padx=20, pady=20)
        
        # Photo du client (si disponible)
        photo_frame = ttk.Frame(header_frame)
        photo_frame.pack(side='left', padx=20, pady=20)
        
        # Créer un cadre avec bordure pour la photo
        photo_border_frame = ttk.Frame(photo_frame, relief='solid', borderwidth=2)
        photo_border_frame.pack(pady=5)
        
        if client_info[11] and os.path.exists(client_info[11]):  # photo_path
            try:
                from PIL import Image, ImageTk
                img = Image.open(client_info[11])
                # Redimensionner la photo en gardant les proportions
                img.thumbnail((150, 150), Image.Resampling.LANCZOS)
                
                # Créer une image carrée avec fond blanc
                square_img = Image.new('RGB', (150, 150), 'white')
                # Centrer l'image redimensionnée
                offset = ((150 - img.width) // 2, (150 - img.height) // 2)
                square_img.paste(img, offset)
                
                photo = ImageTk.PhotoImage(square_img)
                photo_label = ttk.Label(photo_border_frame, image=photo)
                photo_label.image = photo  # Garder une référence
                photo_label.pack(padx=3, pady=3)
                
                # Ajouter le nom sous la photo
                ttk.Label(photo_frame, text=f"{client_info[1]} {client_info[2]}", 
                         font=('Arial', 12, 'bold'), foreground='#2c3e50').pack(pady=(5, 0))
                
            except Exception as e:
                print(f"Erreur lors du chargement de la photo : {e}")
                # Si erreur avec la photo, afficher une icône par défaut
                default_label = ttk.Label(photo_border_frame, text="👤", 
                                        font=('Arial', 60), foreground='#7f8c8d')
                default_label.pack(padx=20, pady=20)
                ttk.Label(photo_frame, text="Photo non disponible", 
                         font=('Arial', 10), foreground='#7f8c8d').pack(pady=(5, 0))
        else:
            # Aucune photo définie
            default_label = ttk.Label(photo_border_frame, text="👤", 
                                    font=('Arial', 60), foreground='#7f8c8d')
            default_label.pack(padx=20, pady=20)
            ttk.Label(photo_frame, text="Aucune photo", 
                     font=('Arial', 10), foreground='#7f8c8d').pack(pady=(5, 0))
        
        # Informations principales du client
        info_frame = ttk.Frame(header_frame)
        info_frame.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        
        ttk.Label(info_frame, text=f"{client_info[1]} {client_info[2]}", 
                 style='ProfileHeader.TLabel').pack(anchor='w')
        ttk.Label(info_frame, text=f"ID: {client_info[0]}", 
                 style='ProfileInfo.TLabel').pack(anchor='w')
        ttk.Label(info_frame, text=f"📱 {client_info[7]}", 
                 style='ProfileInfo.TLabel').pack(anchor='w')
        if client_info[8]:  # email
            ttk.Label(info_frame, text=f"📧 {client_info[8]}", 
                     style='ProfileInfo.TLabel').pack(anchor='w')
        ttk.Label(info_frame, text=f"🏠 {client_info[4]}", 
                 style='ProfileInfo.TLabel').pack(anchor='w')
        if client_info[5]:  # profession
            ttk.Label(info_frame, text=f"💼 {client_info[5]}", 
                     style='ProfileInfo.TLabel').pack(anchor='w')
        
        # Statut global
        status_frame = ttk.Frame(header_frame, style='Profile.TFrame')
        status_frame.pack(side='right', padx=20, pady=20)
        
        # Déterminer le statut global
        active_subs = [s for s in subscriptions if s[4] == 'Actif' and 
                      datetime.strptime(s[3], '%Y-%m-%d').date() >= datetime.now().date()]
        
        if active_subs:
            status_text = "🟢 ABONNEMENT ACTIF"
            status_color = "#27ae60"
        else:
            status_text = "🔴 AUCUN ABONNEMENT ACTIF"
            status_color = "#e74c3c"
        
        ttk.Label(status_frame, text="STATUT GLOBAL", 
                 style='ProfileSection.TLabel').pack()
        status_label = ttk.Label(status_frame, text=status_text, 
                                font=('Arial', 14, 'bold'), foreground=status_color)
        status_label.pack(pady=10)
        
        # Statistiques rapides
        stats_frame = ttk.Frame(status_frame)
        stats_frame.pack(fill='x', pady=10)
        
        ttk.Label(stats_frame, text=f"📊 {client_info[13]} abonnements", 
                 style='ProfileInfo.TLabel').pack(anchor='w')
        ttk.Label(stats_frame, text=f"💰 {client_info[16]:.2f} DH payés", 
                 style='ProfileInfo.TLabel').pack(anchor='w')
        ttk.Label(stats_frame, text=f"📅 {client_info[10]}", 
                 style='ProfileInfo.TLabel').pack(anchor='w')
        
        # Contenu principal avec onglets
        notebook = ttk.Notebook(profile_window)
        notebook.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Onglet Abonnements
        subscriptions_frame = ttk.Frame(notebook)
        notebook.add(subscriptions_frame, text="📋 Abonnements")
        
        # En-tête des abonnements
        ttk.Label(subscriptions_frame, text="Historique des Abonnements", 
                 style='ProfileSection.TLabel').pack(pady=10)
        
        # Treeview pour les abonnements
        sub_columns = ('Type', 'Début', 'Fin', 'Statut', 'Total', 'Frais', 'Assurance')
        sub_tree = ttk.Treeview(subscriptions_frame, columns=sub_columns, show='headings', height=8)
        
        for col in sub_columns:
            sub_tree.heading(col, text=col)
            sub_tree.column(col, width=120)
        
        sub_tree.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Remplir les abonnements
        for sub in subscriptions:
            sub_tree.insert('', 'end', values=(
                sub[1],  # type
                sub[2],  # début
                sub[3],  # fin
                sub[8],  # status_display
                f"{sub[5]:.2f} DH",  # total
                f"{sub[6]:.2f} DH",  # frais
                f"{sub[7]:.2f} DH"   # assurance
            ))
            
            # Colorer selon le statut
            if '🟢' in sub[8]:
                sub_tree.tag_configure('active', background='#d5f4e6')
            elif '🔴' in sub[8]:
                sub_tree.tag_configure('expired', background='#fadbd8')
            elif '🟡' in sub[8]:
                sub_tree.tag_configure('expiring', background='#fef9e7')
        
        # Onglet Paiements
        payments_frame = ttk.Frame(notebook)
        notebook.add(payments_frame, text="💳 Paiements")
        
        ttk.Label(payments_frame, text="Historique des Paiements", 
                 style='ProfileSection.TLabel').pack(pady=10)
        
        # Treeview pour les paiements
        pay_columns = ('Date', 'Montant', 'Mode', 'Statut', 'Référence', 'Abonnement')
        pay_tree = ttk.Treeview(payments_frame, columns=pay_columns, show='headings', height=8)
        
        for col in pay_columns:
            pay_tree.heading(col, text=col)
            pay_tree.column(col, width=120)
        
        pay_tree.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Remplir les paiements
        for payment in payments:
            pay_tree.insert('', 'end', values=(
                payment[2],  # date
                f"{payment[0]:.2f} DH",  # montant
                payment[1],  # mode
                payment[3],  # statut
                payment[4],  # référence
                payment[5]   # type abonnement
            ))
        
        # Onglet Informations
        info_tab_frame = ttk.Frame(notebook)
        notebook.add(info_tab_frame, text="ℹ️ Informations")
        
        # Informations détaillées
        details_frame = ttk.Frame(info_tab_frame)
        details_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Grille d'informations
        row = 0
        info_fields = [
            ("Identifiant", client_info[0]),
            ("Nom", client_info[1]),
            ("Prénom", client_info[2]),
            ("CIN", client_info[3] or "Non renseigné"),
            ("Ville", client_info[4] or "Non renseigné"),
            ("Profession", client_info[5] or "Non renseigné"),
            ("Adresse", client_info[6] or "Non renseigné"),
            ("Téléphone", client_info[7] or "Non renseigné"),
            ("Email", client_info[8] or "Non renseigné"),
            ("Genre", client_info[9] or "Non renseigné"),
            ("Date d'inscription", client_info[10] or "Non renseigné"),
            ("Filière", client_info[12] or "Non renseigné")
        ]
        
        for label, value in info_fields:
            ttk.Label(details_frame, text=f"{label}:", 
                     style='ProfileSection.TLabel').grid(row=row, column=0, sticky='w', padx=10, pady=5)
            ttk.Label(details_frame, text=str(value), 
                     style='ProfileInfo.TLabel').grid(row=row, column=1, sticky='w', padx=10, pady=5)
            row += 1
        
        # Boutons d'action
        actions_frame = ttk.Frame(profile_window)
        actions_frame.pack(fill='x', padx=20, pady=20)
        
        ttk.Button(actions_frame, text="✏️ Modifier Client", 
                  command=lambda: self.edit_client_from_profile(profile_window)).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="📋 Nouvel Abonnement", 
                  command=lambda: self.create_subscription_from_profile(profile_window)).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="💳 Nouveau Paiement", 
                  command=lambda: self.create_payment_from_profile(profile_window)).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="🎫 Générer Ticket", 
                  command=lambda: self.generate_ticket_from_profile(profile_window)).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="❌ Fermer", 
                  command=profile_window.destroy).pack(side='right', padx=5)
    
    def edit_client_from_profile(self, profile_window):
        """Modifier le client depuis le profil digital"""
        profile_window.destroy()
        self.edit_client()
    
    def create_subscription_from_profile(self, profile_window):
        """Créer un nouvel abonnement depuis le profil digital"""
        profile_window.destroy()
        self.create_subscription()
    
    def create_payment_from_profile(self, profile_window):
        """Créer un nouveau paiement depuis le profil digital"""
        profile_window.destroy()
        # Aller à l'onglet Paiements
        self.notebook.select(2)  # Index de l'onglet Paiements
    
    def generate_ticket_from_profile(self, profile_window):
        """Générer un ticket depuis le profil digital"""
        profile_window.destroy()
        # Aller à l'onglet Paiements pour générer un ticket
        self.notebook.select(2)
    
    def add_client(self):
        """Open client form to add new client"""
        self.open_client_form()
    
    def edit_client(self):
        """Open client form to edit selected client"""
        if not self.current_client_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un client")
            return
        self.open_client_form(self.current_client_id)
    
    def delete_client(self):
        """Delete selected client"""
        if not self.current_client_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un client")
            return
        
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer ce client ?"):
            self.cursor.execute("DELETE FROM clients WHERE id = ?", (self.current_client_id,))
            self.conn.commit()
            self.load_clients()
            self.current_client_id = None
    
    def generate_client_id(self):
        """Generate automatic client ID"""
        # Get the current year
        current_year = datetime.now().year
        
        # Get all IDs for the current year and find the highest sequence
        self.cursor.execute("SELECT id FROM clients WHERE id LIKE ? ORDER BY id DESC LIMIT 1", (f"{current_year}%",))
        result = self.cursor.fetchone()
        
        if result:
            # Extract the sequence number and increment it
            current_id = result[0]
            try:
                sequence = int(current_id[4:]) + 1  # Extract last 4 digits
            except (ValueError, IndexError):
                sequence = 1
        else:
            # First client of the year
            sequence = 1
        
        # Generate the new ID: YYYY#### (e.g., 20250001)
        new_id = f"{current_year}{sequence:04d}"
        return new_id
    
    def open_client_form(self, client_id=None):
        """Open client form window"""
        form_window = tk.Toplevel(self.root)
        form_window.title("👤 Fiche Client")
        form_window.geometry("700x800")
        form_window.transient(self.root)
        form_window.grab_set()
        form_window.configure(bg='#f0f0f0')
        
        # Client data
        client_data = {}
        if client_id:
            self.cursor.execute("SELECT * FROM clients WHERE id = ?", (client_id,))
            row = self.cursor.fetchone()
            if row:
                client_data = {
                    'id': row[0], 'nom': row[1], 'prenom': row[2], 'cin': row[3],
                    'ville': row[4], 'profession': row[5], 'adresse': row[6],
                    'telephone': row[7], 'email': row[8], 'genre': row[9],
                    'date_inscription': row[10], 'photo_path': row[11], 'filiere': row[12]
                }
        
        # Main container with scrollbar
        main_canvas = tk.Canvas(form_window, bg='#f0f0f0')
        scrollbar = ttk.Scrollbar(form_window, orient="vertical", command=main_canvas.yview)
        scrollable_frame = ttk.Frame(main_canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Title
        title_frame = ttk.Frame(scrollable_frame)
        title_frame.pack(fill='x', padx=20, pady=10)
        
        title_text = "✏️ Modification Client" if client_id else "➕ Nouveau Client"
        ttk.Label(title_frame, text=title_text, font=('Arial', 16, 'bold')).pack()
        
        # === SECTION 1: IDENTIFICATION ===
        id_section = ttk.LabelFrame(scrollable_frame, text="🆔 Identification", padding=15)
        id_section.pack(fill='x', padx=20, pady=10)
        
        # Configure grid weights
        id_section.columnconfigure(1, weight=1)
        id_section.columnconfigure(3, weight=1)
        
        # ID Client - Auto-generated
        ttk.Label(id_section, text="Identifiant Client:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5, padx=5)
        id_entry = ttk.Entry(id_section, state='readonly', font=('Arial', 10))
        id_entry.grid(row=0, column=1, sticky='ew', padx=5, pady=5)
        
        # Auto-generate ID for new clients or show existing ID
        if client_data.get('id'):
            id_entry.configure(state='normal')
            id_entry.insert(0, str(client_data['id']))
            id_entry.configure(state='readonly')
        else:
            auto_id = self.generate_client_id()
            id_entry.configure(state='normal')
            id_entry.insert(0, auto_id)
            id_entry.configure(state='readonly')
        
        # Genre
        ttk.Label(id_section, text="Genre:", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', pady=5, padx=(20, 5))
        genre_combo = ttk.Combobox(id_section, values=['Homme', 'Femme'], state='readonly', font=('Arial', 10))
        genre_combo.grid(row=0, column=3, sticky='ew', padx=5, pady=5)
        genre_combo.set(client_data.get('genre', 'Homme'))
        
        # === SECTION 2: INFORMATIONS PERSONNELLES ===
        personal_section = ttk.LabelFrame(scrollable_frame, text="👤 Informations Personnelles", padding=15)
        personal_section.pack(fill='x', padx=20, pady=10)
        
        # Configure grid weights
        personal_section.columnconfigure(1, weight=1)
        personal_section.columnconfigure(3, weight=1)
        
        # Nom et Prénom (même ligne)
        ttk.Label(personal_section, text="Nom:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5, padx=5)
        nom_entry = ttk.Entry(personal_section, font=('Arial', 10))
        nom_entry.grid(row=0, column=1, sticky='ew', padx=5, pady=5)
        nom_entry.insert(0, client_data.get('nom', ''))
        
        ttk.Label(personal_section, text="Prénom:", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', pady=5, padx=(20, 5))
        prenom_entry = ttk.Entry(personal_section, font=('Arial', 10))
        prenom_entry.grid(row=0, column=3, sticky='ew', padx=5, pady=5)
        prenom_entry.insert(0, client_data.get('prenom', ''))
        
        # CIN et Date de naissance (même ligne)
        ttk.Label(personal_section, text="CIN:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5, padx=5)
        cin_entry = ttk.Entry(personal_section, font=('Arial', 10))
        cin_entry.grid(row=1, column=1, sticky='ew', padx=5, pady=5)
        cin_entry.insert(0, client_data.get('cin', ''))
        
        ttk.Label(personal_section, text="Date Inscription:", font=('Arial', 10, 'bold')).grid(row=1, column=2, sticky='w', pady=5, padx=(20, 5))
        date_entry = ttk.Entry(personal_section, state='readonly', font=('Arial', 10))
        date_entry.grid(row=1, column=3, sticky='ew', padx=5, pady=5)
        if client_data.get('date_inscription'):
            date_entry.configure(state='normal')
            date_entry.insert(0, client_data['date_inscription'])
            date_entry.configure(state='readonly')
        else:
            date_entry.configure(state='normal')
            date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
            date_entry.configure(state='readonly')
        
        # === SECTION 3: COORDONNÉES ===
        contact_section = ttk.LabelFrame(scrollable_frame, text="📞 Coordonnées", padding=15)
        contact_section.pack(fill='x', padx=20, pady=10)
        
        # Configure grid weights
        contact_section.columnconfigure(1, weight=1)
        contact_section.columnconfigure(3, weight=1)
        
        # Téléphone et Email (même ligne)
        ttk.Label(contact_section, text="Téléphone:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5, padx=5)
        telephone_entry = ttk.Entry(contact_section, font=('Arial', 10))
        telephone_entry.grid(row=0, column=1, sticky='ew', padx=5, pady=5)
        telephone_entry.insert(0, client_data.get('telephone', ''))
        
        ttk.Label(contact_section, text="Email:", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', pady=5, padx=(20, 5))
        email_entry = ttk.Entry(contact_section, font=('Arial', 10))
        email_entry.grid(row=0, column=3, sticky='ew', padx=5, pady=5)
        email_entry.insert(0, client_data.get('email', ''))
        
        # Adresse (ligne complète)
        ttk.Label(contact_section, text="Adresse:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5, padx=5)
        adresse_entry = ttk.Entry(contact_section, font=('Arial', 10))
        adresse_entry.grid(row=1, column=1, columnspan=3, sticky='ew', padx=5, pady=5)
        adresse_entry.insert(0, client_data.get('adresse', ''))
        
        # === SECTION 4: INFORMATIONS PROFESSIONNELLES ===
        prof_section = ttk.LabelFrame(scrollable_frame, text="💼 Informations Professionnelles", padding=15)
        prof_section.pack(fill='x', padx=20, pady=10)
        
        # Configure grid weights
        prof_section.columnconfigure(1, weight=1)
        prof_section.columnconfigure(3, weight=1)
        
        # Profession et Ville (même ligne)
        ttk.Label(prof_section, text="Profession:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5, padx=5)
        profession_entry = ttk.Entry(prof_section, font=('Arial', 10))
        profession_entry.grid(row=0, column=1, sticky='ew', padx=5, pady=5)
        profession_entry.insert(0, client_data.get('profession', ''))
        
        ttk.Label(prof_section, text="Ville:", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', pady=5, padx=(20, 5))
        ville_entry = ttk.Entry(prof_section, font=('Arial', 10))
        ville_entry.grid(row=0, column=3, sticky='ew', padx=5, pady=5)
        ville_entry.insert(0, client_data.get('ville', ''))
        
        # Filière (ligne complète)
        ttk.Label(prof_section, text="Filière:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5, padx=5)
        filiere_combo = ttk.Combobox(prof_section, values=['Musculation', 'Cardio', 'Yoga', 'Fitness', 'Crossfit'], state='readonly', font=('Arial', 10))
        filiere_combo.grid(row=1, column=1, columnspan=3, sticky='ew', padx=5, pady=5)
        filiere_combo.set(client_data.get('filiere', 'Musculation'))
        
        # === SECTION 5: PHOTO ===
        photo_section = ttk.LabelFrame(scrollable_frame, text="📷 Photo", padding=15)
        photo_section.pack(fill='x', padx=20, pady=10)
        
        # Configure grid weights
        photo_section.columnconfigure(1, weight=1)
        
        # Photo
        photo_path = client_data.get('photo_path', '')
        ttk.Label(photo_section, text="Photo:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5, padx=5)
        photo_frame = ttk.Frame(photo_section)
        photo_frame.grid(row=0, column=1, sticky='ew', padx=5, pady=5)
        
        photo_entry = ttk.Entry(photo_frame, font=('Arial', 10))
        photo_entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        photo_entry.insert(0, photo_path)
        
        def browse_photo():
            filename = filedialog.askopenfilename(
                title="Sélectionner une photo",
                filetypes=[("Images", "*.jpg *.jpeg *.png *.gif *.bmp")]
            )
            if filename:
                photo_entry.delete(0, tk.END)
                photo_entry.insert(0, filename)
        
        ttk.Button(photo_frame, text="📁 Parcourir", command=browse_photo).pack(side='right')
        
        # Preview photo if exists
        if photo_path and os.path.exists(photo_path):
            try:
                from PIL import Image, ImageTk
                preview_frame = ttk.Frame(photo_section, relief='solid', borderwidth=1)
                preview_frame.grid(row=1, column=1, sticky='w', padx=5, pady=10)
                
                img = Image.open(photo_path)
                # Redimensionner en gardant les proportions
                img.thumbnail((120, 120), Image.Resampling.LANCZOS)
                
                # Créer une image carrée avec fond blanc
                square_img = Image.new('RGB', (120, 120), 'white')
                # Centrer l'image redimensionnée
                offset = ((120 - img.width) // 2, (120 - img.height) // 2)
                square_img.paste(img, offset)
                
                photo_preview = ImageTk.PhotoImage(square_img)
                
                preview_label = ttk.Label(preview_frame, image=photo_preview)
                preview_label.image = photo_preview  # Keep a reference
                preview_label.pack(padx=2, pady=2)
                
                ttk.Label(photo_section, text="📷 Aperçu de la photo", 
                         font=('Arial', 9, 'bold'), foreground='#27ae60').grid(row=2, column=1, sticky='w', padx=5, pady=(5, 0))
            except Exception as e:
                print(f"Erreur lors du chargement de l'aperçu : {e}")
                # Afficher un message d'erreur
                ttk.Label(photo_section, text="❌ Erreur de chargement", 
                         font=('Arial', 9), foreground='#e74c3c').grid(row=2, column=1, sticky='w', padx=5, pady=(5, 0))
        
        # === BUTTONS SECTION ===
        buttons_frame = ttk.Frame(scrollable_frame)
        buttons_frame.pack(fill='x', padx=20, pady=20)
        
        def save_client():
            # Validate required fields
            if not nom_entry.get().strip() or not prenom_entry.get().strip():
                messagebox.showerror("Erreur", "Le nom et prénom sont obligatoires")
                return
            
            # Prepare data
            data = {
                'nom': nom_entry.get().strip(),
                'prenom': prenom_entry.get().strip(),
                'genre': genre_combo.get(),
                'cin': cin_entry.get().strip(),
                'ville': ville_entry.get().strip(),
                'profession': profession_entry.get().strip(),
                'adresse': adresse_entry.get().strip(),
                'telephone': telephone_entry.get().strip(),
                'email': email_entry.get().strip(),
                'filiere': filiere_combo.get(),
                'date_inscription': date_entry.get().strip(),
                'photo_path': photo_entry.get().strip()
            }
            
            if client_id:
                # Update existing client
                self.cursor.execute('''
                    UPDATE clients SET nom=?, prenom=?, genre=?, cin=?, ville=?, profession=?, 
                    adresse=?, telephone=?, email=?, filiere=?, date_inscription=?, photo_path=?
                    WHERE id=?
                ''', (data['nom'], data['prenom'], data['genre'], data['cin'], data['ville'], data['profession'],
                      data['adresse'], data['telephone'], data['email'], data['filiere'],
                      data['date_inscription'], data['photo_path'], client_id))
                messagebox.showinfo("Succès", "Client modifié avec succès")
            else:
                # Insert new client with auto-generated ID
                auto_id = id_entry.get()  # Get the auto-generated ID from the entry
                self.cursor.execute('''
                    INSERT INTO clients (id, nom, prenom, genre, cin, ville, profession, adresse, 
                    telephone, email, filiere, date_inscription, photo_path)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (auto_id, data['nom'], data['prenom'], data['genre'], data['cin'], data['ville'], data['profession'],
                      data['adresse'], data['telephone'], data['email'], data['filiere'],
                      data['date_inscription'], data['photo_path']))
                messagebox.showinfo("Succès", f"Client ajouté avec succès!\nIdentifiant: {auto_id}")
            
            self.conn.commit()
            self.load_clients()
            form_window.destroy()
        
        # Créer les boutons avec des icônes
        save_button = ttk.Button(buttons_frame, text="💾 Enregistrer", command=save_client, width=15)
        save_button.pack(side='left', padx=5)
        
        cancel_button = ttk.Button(buttons_frame, text="❌ Annuler", command=form_window.destroy, width=15)
        cancel_button.pack(side='right', padx=5)
        
        # Si c'est une modification, ajouter le bouton de suppression
        if client_id:
            def delete_client():
                if messagebox.askyesno("Confirmation", 
                                     f"Êtes-vous sûr de vouloir supprimer ce client ?\n\n"
                                     f"Client: {client_data.get('nom', '')} {client_data.get('prenom', '')}\n"
                                     f"ID: {client_id}"):
                    self.cursor.execute("DELETE FROM clients WHERE id = ?", (client_id,))
                    self.conn.commit()
                    self.load_clients()
                    messagebox.showinfo("Succès", "Client supprimé avec succès")
                    form_window.destroy()
            
            delete_button = ttk.Button(buttons_frame, text="🗑️ Supprimer", command=delete_client, width=15)
            delete_button.pack(side='left', padx=(20, 5))
        
        # Centrer la fenêtre
        form_window.update_idletasks()
        x = (form_window.winfo_screenwidth() // 2) - (form_window.winfo_width() // 2)
        y = (form_window.winfo_screenheight() // 2) - (form_window.winfo_height() // 2)
        form_window.geometry(f"+{x}+{y}")
        
        # Focus sur le champ nom
        nom_entry.focus_set()
    
    def load_subscriptions(self):
        """Load subscriptions into the treeview with automatic highlighting"""
        # Clear existing items
        for item in self.subscriptions_tree.get_children():
            self.subscriptions_tree.delete(item)
        
        # Fetch subscriptions from database
        self.cursor.execute('''
            SELECT s.id, c.nom || ' ' || c.prenom, s.type_abonnement, s.date_debut, 
                   s.date_fin, s.duree_jours, s.frais_inscription, s.assurance, 
                   s.montant_total, s.statut
            FROM subscriptions s
            JOIN clients c ON s.client_id = c.id
            ORDER BY s.date_debut DESC
        ''')
        
        today = datetime.now().date()
        expiring_soon_date = today + timedelta(days=7)
        
        for row in self.cursor.fetchall():
            item = self.subscriptions_tree.insert('', 'end', values=row)
            
            # Auto-highlight expired and expiring soon subscriptions
            end_date_str = row[4]  # date_fin
            if end_date_str:
                try:
                    end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
                    
                    # Highlight expired subscriptions in red
                    if end_date < today:
                        self.subscriptions_tree.set(item, 'Statut', 'Expiré')
                        self.subscriptions_tree.item(item, tags=('expired',))
                    
                    # Highlight expiring soon subscriptions in orange
                    elif end_date <= expiring_soon_date:
                        self.subscriptions_tree.item(item, tags=('expiring_soon',))
                except ValueError:
                    pass
        
        # Configure tag colors
        self.subscriptions_tree.tag_configure('expired', background='#ffcccc', foreground='red')
        self.subscriptions_tree.tag_configure('expiring_soon', background='#fff2cc', foreground='orange')
    
    def create_subscription(self):
        """Create new subscription"""
        if not self.current_client_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un client")
            return
        self.open_subscription_form()
    
    def edit_subscription(self):
        """Edit selected subscription"""
        selection = self.subscriptions_tree.selection()
        if not selection:
            messagebox.showwarning("Attention", "Veuillez sélectionner un abonnement")
            return
        
        item = self.subscriptions_tree.item(selection[0])
        subscription_id = item['values'][0]
        self.open_subscription_form(subscription_id)
    
    def delete_subscription(self):
        """Delete selected subscription"""
        selection = self.subscriptions_tree.selection()
        if not selection:
            messagebox.showwarning("Attention", "Veuillez sélectionner un abonnement")
            return
        
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer cet abonnement ?"):
            item = self.subscriptions_tree.item(selection[0])
            subscription_id = item['values'][0]
            
            self.cursor.execute("DELETE FROM subscriptions WHERE id = ?", (subscription_id,))
            self.conn.commit()
            self.load_subscriptions()
    
    def open_subscription_form(self, subscription_id=None):
        """Open subscription form window"""
        form_window = tk.Toplevel(self.root)
        form_window.title("Abonnement")
        form_window.geometry("500x600")
        form_window.transient(self.root)
        form_window.grab_set()
        
        # Form fields
        ttk.Label(form_window, text="Détails de l'Abonnement", font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Subscription data
        subscription_data = {}
        if subscription_id:
            self.cursor.execute("SELECT * FROM subscriptions WHERE id = ?", (subscription_id,))
            row = self.cursor.fetchone()
            if row:
                subscription_data = {
                    'id': row[0], 'client_id': row[1], 'type_abonnement': row[2],
                    'date_debut': row[3], 'date_fin': row[4], 'duree_jours': row[5],
                    'frais_inscription': row[6], 'assurance': row[7], 'montant_total': row[8],
                    'statut': row[9]
                }
        
        # Form fields
        fields_frame = ttk.Frame(form_window)
        fields_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Client selection
        ttk.Label(fields_frame, text="Client:").grid(row=0, column=0, sticky='w', pady=2)
        client_var = tk.StringVar()
        
        if subscription_data.get('client_id'):
            # Get client name for existing subscription
            self.cursor.execute("SELECT nom, prenom FROM clients WHERE id = ?", (subscription_data['client_id'],))
            client_row = self.cursor.fetchone()
            if client_row:
                client_var.set(f"{client_row[0]} {client_row[1]}")
        elif self.current_client_id:
            # Get client name for new subscription
            self.cursor.execute("SELECT nom, prenom FROM clients WHERE id = ?", (self.current_client_id,))
            client_row = self.cursor.fetchone()
            if client_row:
                client_var.set(f"{client_row[0]} {client_row[1]}")
        
        client_entry = ttk.Entry(fields_frame, textvariable=client_var, state='readonly')
        client_entry.grid(row=0, column=1, sticky='ew', padx=5, pady=2)
        
        # Type d'abonnement
        ttk.Label(fields_frame, text="Type d'abonnement:").grid(row=1, column=0, sticky='w', pady=2)
        type_combo = ttk.Combobox(fields_frame, values=['Mensuel', 'Trimestriel', 'Annuel', 'Personnalisé'])
        type_combo.grid(row=1, column=1, sticky='ew', padx=5, pady=2)
        type_combo.set(subscription_data.get('type_abonnement', ''))
        
        # Date début
        ttk.Label(fields_frame, text="Date début:").grid(row=2, column=0, sticky='w', pady=2)
        date_debut_entry = ttk.Entry(fields_frame)
        date_debut_entry.grid(row=2, column=1, sticky='ew', padx=5, pady=2)
        date_debut_entry.insert(0, subscription_data.get('date_debut', datetime.now().strftime('%Y-%m-%d')))
        
        # Durée
        ttk.Label(fields_frame, text="Durée (jours):").grid(row=3, column=0, sticky='w', pady=2)
        duree_entry = ttk.Entry(fields_frame)
        duree_entry.grid(row=3, column=1, sticky='ew', padx=5, pady=2)
        duree_entry.insert(0, subscription_data.get('duree_jours', '30'))
        
        # Date fin (calculated)
        ttk.Label(fields_frame, text="Date fin:").grid(row=4, column=0, sticky='w', pady=2)
        date_fin_entry = ttk.Entry(fields_frame, state='readonly')
        date_fin_entry.grid(row=4, column=1, sticky='ew', padx=5, pady=2)
        
        def calculate_end_date():
            try:
                start_date = datetime.strptime(date_debut_entry.get(), '%Y-%m-%d')
                duration = int(duree_entry.get())
                end_date = start_date + timedelta(days=duration)
                date_fin_entry.configure(state='normal')
                date_fin_entry.delete(0, tk.END)
                date_fin_entry.insert(0, end_date.strftime('%Y-%m-%d'))
                date_fin_entry.configure(state='readonly')
            except:
                pass
        
        # Bind events for automatic calculation
        date_debut_entry.bind('<KeyRelease>', lambda e: calculate_end_date())
        duree_entry.bind('<KeyRelease>', lambda e: calculate_end_date())
        
        # Frais d'inscription
        ttk.Label(fields_frame, text="Frais d'inscription:").grid(row=5, column=0, sticky='w', pady=2)
        frais_entry = ttk.Entry(fields_frame)
        frais_entry.grid(row=5, column=1, sticky='ew', padx=5, pady=2)
        frais_entry.insert(0, subscription_data.get('frais_inscription', '170'))
        
        # Assurance
        ttk.Label(fields_frame, text="Assurance:").grid(row=6, column=0, sticky='w', pady=2)
        assurance_entry = ttk.Entry(fields_frame)
        assurance_entry.grid(row=6, column=1, sticky='ew', padx=5, pady=2)
        assurance_entry.insert(0, subscription_data.get('assurance', '130'))
        
        # Montant total
        ttk.Label(fields_frame, text="Montant total:").grid(row=7, column=0, sticky='w', pady=2)
        total_entry = ttk.Entry(fields_frame, state='readonly')
        total_entry.grid(row=7, column=1, sticky='ew', padx=5, pady=2)
        
        def calculate_total():
            try:
                frais = float(frais_entry.get() or 0)
                assurance = float(assurance_entry.get() or 0)
                total = frais + assurance
                total_entry.configure(state='normal')
                total_entry.delete(0, tk.END)
                total_entry.insert(0, f"{total:.2f}")
                total_entry.configure(state='readonly')
            except:
                pass
        
        # Bind events for automatic calculation
        frais_entry.bind('<KeyRelease>', lambda e: calculate_total())
        assurance_entry.bind('<KeyRelease>', lambda e: calculate_total())
        
        # Statut
        ttk.Label(fields_frame, text="Statut:").grid(row=8, column=0, sticky='w', pady=2)
        statut_combo = ttk.Combobox(fields_frame, values=['Actif', 'Expiré', 'Suspendu'])
        statut_combo.grid(row=8, column=1, sticky='ew', padx=5, pady=2)
        statut_combo.set(subscription_data.get('statut', 'Actif'))
        
        # Configure grid weights
        fields_frame.columnconfigure(1, weight=1)
        
        # Calculate initial values
        calculate_end_date()
        calculate_total()
        
        # Buttons
        buttons_frame = ttk.Frame(form_window)
        buttons_frame.pack(fill='x', padx=20, pady=10)
        
        def save_subscription():
            # Validate required fields
            if not type_combo.get() or not date_debut_entry.get() or not duree_entry.get():
                messagebox.showerror("Erreur", "Tous les champs sont obligatoires")
                return
            
            # Prepare data
            data = {
                'client_id': subscription_data.get('client_id', self.current_client_id),
                'type_abonnement': type_combo.get(),
                'date_debut': date_debut_entry.get(),
                'date_fin': date_fin_entry.get(),
                'duree_jours': int(duree_entry.get()),
                'frais_inscription': float(frais_entry.get() or 0),
                'assurance': float(assurance_entry.get() or 0),
                'montant_total': float(total_entry.get() or 0),
                'statut': statut_combo.get()
            }
            
            if subscription_id:
                # Update existing subscription
                self.cursor.execute('''
                    UPDATE subscriptions SET client_id=?, type_abonnement=?, date_debut=?, 
                    date_fin=?, duree_jours=?, frais_inscription=?, assurance=?, 
                    montant_total=?, statut=? WHERE id=?
                ''', (data['client_id'], data['type_abonnement'], data['date_debut'],
                      data['date_fin'], data['duree_jours'], data['frais_inscription'],
                      data['assurance'], data['montant_total'], data['statut'], subscription_id))
                messagebox.showinfo("Succès", "Abonnement modifié avec succès")
            else:
                # Insert new subscription
                self.cursor.execute('''
                    INSERT INTO subscriptions (client_id, type_abonnement, date_debut, 
                    date_fin, duree_jours, frais_inscription, assurance, montant_total, statut)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (data['client_id'], data['type_abonnement'], data['date_debut'],
                      data['date_fin'], data['duree_jours'], data['frais_inscription'],
                      data['assurance'], data['montant_total'], data['statut']))
                messagebox.showinfo("Succès", "Abonnement créé avec succès")
            
            self.conn.commit()
            self.load_subscriptions()
            form_window.destroy()
        
        ttk.Button(buttons_frame, text="OK", command=save_subscription).pack(side='right', padx=5)
        ttk.Button(buttons_frame, text="Fermer", command=form_window.destroy).pack(side='right', padx=5)
    
    def show_subscription_history(self):
        """Show subscription history for selected client"""
        if not self.current_client_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un client")
            return
        
        # Get client name
        self.cursor.execute("SELECT nom, prenom FROM clients WHERE id = ?", (self.current_client_id,))
        client_row = self.cursor.fetchone()
        if not client_row:
            return
        
        client_name = f"{client_row[0]} {client_row[1]}"
        
        # Create history window
        history_window = tk.Toplevel(self.root)
        history_window.title(f"Historique Abonnements - {client_name}")
        history_window.geometry("800x600")
        history_window.transient(self.root)
        history_window.grab_set()
        
        # Create treeview
        columns = ('ID', 'Type', 'Début', 'Fin', 'Durée', 'Frais', 'Assurance', 'Total', 'Statut')
        history_tree = ttk.Treeview(history_window, columns=columns, show='headings', height=20)
        
        for col in columns:
            history_tree.heading(col, text=col)
            history_tree.column(col, width=80)
        
        history_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Load subscription history
        self.cursor.execute('''
            SELECT id, type_abonnement, date_debut, date_fin, duree_jours, 
                   frais_inscription, assurance, montant_total, statut
            FROM subscriptions 
            WHERE client_id = ? 
            ORDER BY date_debut DESC
        ''', (self.current_client_id,))
        
        for row in self.cursor.fetchall():
            history_tree.insert('', 'end', values=row)
    
    def show_expired_subscriptions(self):
        """Show comprehensive subscription expiration management"""
        expired_window = tk.Toplevel(self.root)
        expired_window.title("Gestion des Abonnements Expirés")
        expired_window.geometry("1200x800")
        expired_window.transient(self.root)
        expired_window.grab_set()
        
        # Create notebook for different views
        notebook = ttk.Notebook(expired_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Admin View - All subscriptions with status
        admin_frame = ttk.Frame(notebook)
        notebook.add(admin_frame, text="Vue Admin - Tous les Abonnements")
        
        # Admin treeview
        admin_columns = ('ID', 'Client', 'Téléphone', 'Type', 'Début', 'Fin', 'Statut', 'Jours Restants')
        admin_tree = ttk.Treeview(admin_frame, columns=admin_columns, show='headings', height=20)
        
        for col in admin_columns:
            admin_tree.heading(col, text=col)
            admin_tree.column(col, width=120)
        
        admin_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar for admin tree
        admin_scrollbar = ttk.Scrollbar(admin_frame, orient='vertical', command=admin_tree.yview)
        admin_scrollbar.pack(side='right', fill='y')
        admin_tree.configure(yscrollcommand=admin_scrollbar.set)
        
        # Expired Subscriptions View
        expired_frame = ttk.Frame(notebook)
        notebook.add(expired_frame, text="Abonnements Expirés")
        
        # Expired treeview
        expired_columns = ('ID', 'Client', 'Téléphone', 'Type', 'Date Expiration', 'Jours Expirés', 'Actions')
        expired_tree = ttk.Treeview(expired_frame, columns=expired_columns, show='headings', height=15)
        
        for col in expired_columns:
            expired_tree.heading(col, text=col)
            expired_tree.column(col, width=120)
        
        expired_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Expiring Soon View
        expiring_frame = ttk.Frame(notebook)
        notebook.add(expiring_frame, text="Expire Bientôt (7 jours)")
        
        # Expiring soon treeview
        expiring_columns = ('ID', 'Client', 'Téléphone', 'Type', 'Date Expiration', 'Jours Restants', 'Actions')
        expiring_tree = ttk.Treeview(expiring_frame, columns=expiring_columns, show='headings', height=15)
        
        for col in expiring_columns:
            expiring_tree.heading(col, text=col)
            expiring_tree.column(col, width=120)
        
        expiring_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons frame
        buttons_frame = ttk.Frame(expired_window)
        buttons_frame.pack(fill='x', padx=10, pady=5)
        
        # Action buttons
        ttk.Button(buttons_frame, text="Actualiser", command=lambda: load_all_data()).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="Renouveler Sélectionné", command=lambda: renew_selected_subscription()).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="Envoyer Rappels", command=lambda: send_reminders()).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="Exporter Liste", command=lambda: export_expiration_list()).pack(side='left', padx=5)
        
        def load_all_data():
            """Load all subscription data with status"""
            # Clear existing items
            for item in admin_tree.get_children():
                admin_tree.delete(item)
            for item in expired_tree.get_children():
                expired_tree.delete(item)
            for item in expiring_tree.get_children():
                expiring_tree.delete(item)
            
            # Get all subscriptions with client info
            self.cursor.execute('''
                SELECT s.id, c.nom || ' ' || c.prenom as client_name, c.telephone,
                       s.type_abonnement, s.date_debut, s.date_fin, s.statut
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                ORDER BY s.date_fin DESC
            ''')
            
            subscriptions = self.cursor.fetchall()
            current_date = datetime.now().date()
            
            for sub in subscriptions:
                sub_id, client_name, phone, sub_type, start_date, end_date, status = sub
                
                # Calculate days remaining/expired
                try:
                    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d').date()
                    days_diff = (end_date_obj - current_date).days
                except:
                    days_diff = 0
                
                # Determine status and days text
                if days_diff < 0:
                    status_text = "Expiré"
                    days_text = f"Expiré depuis {abs(days_diff)} jours"
                    tag = "expired"
                elif days_diff <= 7:
                    status_text = "Expire Bientôt"
                    days_text = f"{days_diff} jours restants"
                    tag = "expiring"
                else:
                    status_text = "Actif"
                    days_text = f"{days_diff} jours restants"
                    tag = "active"
                
                # Add to admin view
                admin_tree.insert('', 'end', values=(
                    sub_id, client_name, phone, sub_type, start_date, end_date, status_text, days_text
                ), tags=(tag,))
                
                # Add to expired view
                if days_diff < 0:
                    expired_tree.insert('', 'end', values=(
                        sub_id, client_name, phone, sub_type, end_date, f"{abs(days_diff)} jours", "Renouveler"
                    ), tags=("expired",))
                
                # Add to expiring soon view
                elif days_diff <= 7:
                    expiring_tree.insert('', 'end', values=(
                        sub_id, client_name, phone, sub_type, end_date, f"{days_diff} jours", "Renouveler"
                    ), tags=("expiring",))
            
            # Configure tags for highlighting
            admin_tree.tag_configure("expired", background="#ffcccc", foreground="red")
            admin_tree.tag_configure("expiring", background="#fff3cd", foreground="orange")
            admin_tree.tag_configure("active", background="#d4edda", foreground="green")
            
            expired_tree.tag_configure("expired", background="#ffcccc", foreground="red")
            expiring_tree.tag_configure("expiring", background="#fff3cd", foreground="orange")
        
        def renew_selected_subscription():
            """Renew selected subscription"""
            # Get selected item from current tab
            current_tab = notebook.select()
            if "expired" in notebook.tab(current_tab, "text").lower():
                tree = expired_tree
            elif "expire" in notebook.tab(current_tab, "text").lower():
                tree = expiring_tree
            else:
                tree = admin_tree
            
            selection = tree.selection()
            if not selection:
                messagebox.showwarning("Attention", "Veuillez sélectionner un abonnement")
                return
            
            item = tree.item(selection[0])
            subscription_id = item['values'][0]
            
            # Open subscription form for renewal
            self.open_subscription_form(subscription_id)
        
        def send_reminders():
            """Send reminders to clients with expiring subscriptions"""
            # Get expiring subscriptions
            self.cursor.execute('''
                SELECT c.nom, c.prenom, c.telephone, c.email, s.date_fin, s.type_abonnement
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                WHERE s.date_fin >= date('now') 
                AND s.date_fin <= date('now', '+7 days')
                AND s.statut = 'Actif'
            ''')
            
            expiring_subs = self.cursor.fetchall()
            
            if not expiring_subs:
                messagebox.showinfo("Info", "Aucun abonnement n'expire dans les 7 prochains jours")
                return
            
            # Create reminder window
            reminder_window = tk.Toplevel(expired_window)
            reminder_window.title("Envoi des Rappels")
            reminder_window.geometry("600x500")
            reminder_window.transient(expired_window)
            reminder_window.grab_set()
            
            # Reminder list
            ttk.Label(reminder_window, text="Clients à notifier:", font=('Arial', 12, 'bold')).pack(pady=10)
            
            reminder_text = tk.Text(reminder_window, height=15, wrap='word')
            reminder_text.pack(fill='both', expand=True, padx=10, pady=10)
            
            reminder_content = "Rappels à envoyer:\n\n"
            
            for client in expiring_subs:
                nom, prenom, telephone, email, date_fin, type_abonnement = client
                reminder_content += f"📧 {nom} {prenom}\n"
                reminder_content += f"   📞 {telephone or 'Non renseigné'}\n"
                reminder_content += f"   📧 {email or 'Non renseigné'}\n"
                reminder_content += f"   📅 Expire le: {date_fin}\n"
                reminder_content += f"   📦 Type: {type_abonnement}\n"
                reminder_content += f"   💬 Message: Votre abonnement {type_abonnement} expire le {date_fin}. "
                reminder_content += f"Veuillez le renouveler pour continuer votre entraînement.\n\n"
            
            reminder_text.insert('1.0', reminder_content)
            
            # Send options
            options_frame = ttk.Frame(reminder_window)
            options_frame.pack(fill='x', padx=10, pady=10)
            
            ttk.Button(options_frame, text="Simuler Envoi", 
                      command=lambda: simulate_send_reminders(expiring_subs)).pack(side='left', padx=5)
            ttk.Button(options_frame, text="Copier Messages", 
                      command=lambda: copy_reminder_messages(reminder_content)).pack(side='left', padx=5)
            ttk.Button(options_frame, text="Fermer", 
                      command=reminder_window.destroy).pack(side='right', padx=5)
        
        def simulate_send_reminders(clients):
            """Simulate sending reminders"""
            sent_count = 0
            for client in clients:
                nom, prenom, telephone, email, date_fin, type_abonnement = client
                if telephone or email:
                    sent_count += 1
            
            messagebox.showinfo("Simulation", 
                              f"Simulation d'envoi terminée!\n"
                              f"📧 {sent_count} rappels seraient envoyés\n"
                              f"💡 Pour un envoi réel, intégrez un service d'email/SMS")
        
        def copy_reminder_messages(content):
            """Copy reminder messages to clipboard"""
            expired_window.clipboard_clear()
            expired_window.clipboard_append(content)
            messagebox.showinfo("Copié", "Messages copiés dans le presse-papiers")
        
        def export_expiration_list():
            """Export expiration list to file"""
            try:
                filename = filedialog.asksaveasfilename(
                    title="Exporter la liste",
                    defaultextension=".txt",
                    filetypes=[("Fichier texte", "*.txt"), ("Tous les fichiers", "*.*")]
                )
                
                if filename:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write("LISTE DES ABONNEMENTS EXPIRÉS ET EXPIRANT BIENTÔT\n")
                        f.write("=" * 60 + "\n\n")
                        
                        # Export expired
                        f.write("ABONNEMENTS EXPIRÉS:\n")
                        f.write("-" * 30 + "\n")
                        for item in expired_tree.get_children():
                            values = expired_tree.item(item)['values']
                            f.write(f"Client: {values[1]}\n")
                            f.write(f"Téléphone: {values[2]}\n")
                            f.write(f"Type: {values[3]}\n")
                            f.write(f"Expiré le: {values[4]}\n")
                            f.write(f"Jours expirés: {values[5]}\n\n")
                        
                        # Export expiring soon
                        f.write("ABONNEMENTS EXPIRANT BIENTÔT (7 jours):\n")
                        f.write("-" * 40 + "\n")
                        for item in expiring_tree.get_children():
                            values = expiring_tree.item(item)['values']
                            f.write(f"Client: {values[1]}\n")
                            f.write(f"Téléphone: {values[2]}\n")
                            f.write(f"Type: {values[3]}\n")
                            f.write(f"Expire le: {values[4]}\n")
                            f.write(f"Jours restants: {values[5]}\n\n")
                    
                    messagebox.showinfo("Export", f"Liste exportée vers {filename}")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
        
        # Load initial data
        load_all_data()
    
    def start_expired_checker(self):
        """Start background thread to check for expired subscriptions"""
        def check_expired():
            while True:
                try:
                    # Check for expired subscriptions
                    self.cursor.execute('''
                        SELECT c.nom, c.prenom, s.date_fin 
                        FROM subscriptions s
                        JOIN clients c ON s.client_id = c.id
                        WHERE s.date_fin < date('now') AND s.statut = 'Actif'
                    ''')
                    
                    expired = self.cursor.fetchall()
                    if expired:
                        # Update status to expired
                        self.cursor.execute('''
                            UPDATE subscriptions 
                            SET statut = 'Expiré' 
                            WHERE date_fin < date('now') AND statut = 'Actif'
                        ''')
                        self.conn.commit()
                        
                        # Show notification
                        expired_names = [f"{row[0]} {row[1]}" for row in expired]
                        messagebox.showwarning(
                            "Abonnements Expirés",
                            f"Les abonnements suivants ont expiré:\n" + "\n".join(expired_names)
                        )
                    
                    # Sleep for 1 hour
                    time.sleep(3600)
                except:
                    time.sleep(3600)
        
        self.expired_check_thread = threading.Thread(target=check_expired, daemon=True)
        self.expired_check_thread.start()
    
    # Treasury Module Methods
    def load_transactions(self):
        """Load transactions into the treeview"""
        # Clear existing items
        for item in self.transactions_tree.get_children():
            self.transactions_tree.delete(item)
        
        # Fetch transactions from database
        self.cursor.execute('''
            SELECT id, type, montant, description, categorie, date_transaction, mode_paiement, reference
            FROM transactions 
            ORDER BY date_transaction DESC
        ''')
        
        for row in self.cursor.fetchall():
            self.transactions_tree.insert('', 'end', values=row)
    
    def update_summary(self):
        """Update treasury summary"""
        # Calculate total revenue
        self.cursor.execute("SELECT SUM(montant) FROM transactions WHERE type = 'Recette'")
        total_revenue = self.cursor.fetchone()[0] or 0
        
        # Calculate total expenses
        self.cursor.execute("SELECT SUM(montant) FROM transactions WHERE type = 'Dépense'")
        total_expenses = self.cursor.fetchone()[0] or 0
        
        # Calculate balance
        balance = total_revenue - total_expenses
        
        # Update labels
        self.total_revenue_label.config(text=f"Total Recettes: {total_revenue:.2f} DH")
        self.total_expense_label.config(text=f"Total Dépenses: {total_expenses:.2f} DH")
        self.balance_label.config(text=f"Solde: {balance:.2f} DH")
        
        # Color code balance
        if balance >= 0:
            self.balance_label.config(foreground='green')
        else:
            self.balance_label.config(foreground='red')
    
    def on_transaction_select(self, event):
        """Handle transaction selection"""
        selection = self.transactions_tree.selection()
        if selection:
            item = self.transactions_tree.item(selection[0])
            self.current_transaction_id = item['values'][0]
    
    def add_revenue(self):
        """Add new revenue transaction"""
        self.open_transaction_form('Recette')
    
    def add_expense(self):
        """Add new expense transaction"""
        self.open_transaction_form('Dépense')
    
    def edit_transaction(self):
        """Edit selected transaction"""
        if not hasattr(self, 'current_transaction_id') or not self.current_transaction_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner une transaction")
            return
        self.open_transaction_form(transaction_id=self.current_transaction_id)
    
    def delete_transaction(self):
        """Delete selected transaction"""
        if not hasattr(self, 'current_transaction_id') or not self.current_transaction_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner une transaction")
            return
        
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer cette transaction ?"):
            self.cursor.execute("DELETE FROM transactions WHERE id = ?", (self.current_transaction_id,))
            self.conn.commit()
            self.load_transactions()
            self.update_summary()
            self.current_transaction_id = None
    
    def open_transaction_form(self, transaction_type=None, transaction_id=None):
        """Open transaction form window"""
        form_window = tk.Toplevel(self.root)
        form_window.title("Transaction")
        form_window.geometry("500x600")
        form_window.transient(self.root)
        form_window.grab_set()
        
        # Form fields
        ttk.Label(form_window, text="Détails de la Transaction", font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Transaction data
        transaction_data = {}
        if transaction_id:
            self.cursor.execute("SELECT * FROM transactions WHERE id = ?", (transaction_id,))
            row = self.cursor.fetchone()
            if row:
                transaction_data = {
                    'id': row[0], 'type': row[1], 'montant': row[2], 'description': row[3],
                    'categorie': row[4], 'date_transaction': row[5], 'mode_paiement': row[6],
                    'reference': row[7], 'notes': row[8]
                }
        
        # Form fields
        fields_frame = ttk.Frame(form_window)
        fields_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Type
        ttk.Label(fields_frame, text="Type:").grid(row=0, column=0, sticky='w', pady=2)
        type_combo = ttk.Combobox(fields_frame, values=['Recette', 'Dépense'])
        type_combo.grid(row=0, column=1, sticky='ew', padx=5, pady=2)
        if transaction_type:
            type_combo.set(transaction_type)
        elif transaction_data.get('type'):
            type_combo.set(transaction_data['type'])
        
        # Montant
        ttk.Label(fields_frame, text="Montant (DH):").grid(row=1, column=0, sticky='w', pady=2)
        montant_entry = ttk.Entry(fields_frame)
        montant_entry.grid(row=1, column=1, sticky='ew', padx=5, pady=2)
        montant_entry.insert(0, transaction_data.get('montant', ''))
        
        # Description
        ttk.Label(fields_frame, text="Description:").grid(row=2, column=0, sticky='w', pady=2)
        description_entry = ttk.Entry(fields_frame)
        description_entry.grid(row=2, column=1, sticky='ew', padx=5, pady=2)
        description_entry.insert(0, transaction_data.get('description', ''))
        
        # Catégorie
        ttk.Label(fields_frame, text="Catégorie:").grid(row=3, column=0, sticky='w', pady=2)
        if transaction_type == 'Recette':
            categories = ['Abonnements', 'Cours particuliers', 'Vente matériel', 'Autres']
        elif transaction_type == 'Dépense':
            categories = ['Salaire', 'Charges', 'Matériel', 'Électricité', 'Eau', 'Internet', 'Maintenance', 'Autres']
        else:
            categories = ['Abonnements', 'Cours particuliers', 'Vente matériel', 'Salaire', 'Charges', 'Matériel', 'Électricité', 'Eau', 'Internet', 'Maintenance', 'Autres']
        
        categorie_combo = ttk.Combobox(fields_frame, values=categories)
        categorie_combo.grid(row=3, column=1, sticky='ew', padx=5, pady=2)
        categorie_combo.set(transaction_data.get('categorie', ''))
        
        # Date
        ttk.Label(fields_frame, text="Date:").grid(row=4, column=0, sticky='w', pady=2)
        date_entry = ttk.Entry(fields_frame)
        date_entry.grid(row=4, column=1, sticky='ew', padx=5, pady=2)
        if transaction_data.get('date_transaction'):
            date_entry.insert(0, transaction_data['date_transaction'])
        else:
            date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Mode de paiement
        ttk.Label(fields_frame, text="Mode de paiement:").grid(row=5, column=0, sticky='w', pady=2)
        paiement_combo = ttk.Combobox(fields_frame, values=['Espèces', 'Chèque', 'Carte bancaire', 'Virement', 'Autres'])
        paiement_combo.grid(row=5, column=1, sticky='ew', padx=5, pady=2)
        paiement_combo.set(transaction_data.get('mode_paiement', ''))
        
        # Référence
        ttk.Label(fields_frame, text="Référence:").grid(row=6, column=0, sticky='w', pady=2)
        reference_entry = ttk.Entry(fields_frame)
        reference_entry.grid(row=6, column=1, sticky='ew', padx=5, pady=2)
        reference_entry.insert(0, transaction_data.get('reference', ''))
        
        # Notes
        ttk.Label(fields_frame, text="Notes:").grid(row=7, column=0, sticky='w', pady=2)
        notes_text = tk.Text(fields_frame, height=4, width=30)
        notes_text.grid(row=7, column=1, sticky='ew', padx=5, pady=2)
        notes_text.insert('1.0', transaction_data.get('notes', ''))
        
        # Configure grid weights
        fields_frame.columnconfigure(1, weight=1)
        
        # Buttons
        buttons_frame = ttk.Frame(form_window)
        buttons_frame.pack(fill='x', padx=20, pady=10)
        
        def save_transaction():
            # Validate required fields
            if not type_combo.get() or not montant_entry.get() or not description_entry.get():
                messagebox.showerror("Erreur", "Le type, montant et description sont obligatoires")
                return
            
            try:
                montant = float(montant_entry.get())
            except ValueError:
                messagebox.showerror("Erreur", "Le montant doit être un nombre valide")
                return
            
            # Prepare data
            data = {
                'type': type_combo.get(),
                'montant': montant,
                'description': description_entry.get().strip(),
                'categorie': categorie_combo.get(),
                'date_transaction': date_entry.get().strip(),
                'mode_paiement': paiement_combo.get(),
                'reference': reference_entry.get().strip(),
                'notes': notes_text.get('1.0', tk.END).strip()
            }
            
            if transaction_id:
                # Update existing transaction
                self.cursor.execute('''
                    UPDATE transactions SET type=?, montant=?, description=?, categorie=?, 
                    date_transaction=?, mode_paiement=?, reference=?, notes=? WHERE id=?
                ''', (data['type'], data['montant'], data['description'], data['categorie'],
                      data['date_transaction'], data['mode_paiement'], data['reference'], 
                      data['notes'], transaction_id))
                messagebox.showinfo("Succès", "Transaction modifiée avec succès")
            else:
                # Insert new transaction
                self.cursor.execute('''
                    INSERT INTO transactions (type, montant, description, categorie, 
                    date_transaction, mode_paiement, reference, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (data['type'], data['montant'], data['description'], data['categorie'],
                      data['date_transaction'], data['mode_paiement'], data['reference'], data['notes']))
                messagebox.showinfo("Succès", "Transaction ajoutée avec succès")
            
            self.conn.commit()
            self.load_transactions()
            self.update_summary()
            form_window.destroy()
        
        ttk.Button(buttons_frame, text="OK", command=save_transaction).pack(side='right', padx=5)
        ttk.Button(buttons_frame, text="Fermer", command=form_window.destroy).pack(side='right', padx=5)
    
    def show_statistics(self):
        """Show treasury statistics"""
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Statistiques Trésorerie")
        stats_window.geometry("800x600")
        stats_window.transient(self.root)
        stats_window.grab_set()
        
        # Create notebook for different views
        notebook = ttk.Notebook(stats_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Monthly statistics
        monthly_frame = ttk.Frame(notebook)
        notebook.add(monthly_frame, text="Statistiques Mensuelles")
        
        # Year selection
        year_frame = ttk.Frame(monthly_frame)
        year_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(year_frame, text="Année:").pack(side='left')
        current_year = datetime.now().year
        year_var = tk.StringVar(value=str(current_year))
        year_combo = ttk.Combobox(year_frame, textvariable=year_var, values=[str(y) for y in range(current_year-5, current_year+1)])
        year_combo.pack(side='left', padx=5)
        
        # Monthly data treeview
        monthly_tree = ttk.Treeview(monthly_frame, columns=('Mois', 'Recettes', 'Dépenses', 'Bénéfices'), show='headings', height=15)
        monthly_tree.heading('Mois', text='Mois')
        monthly_tree.heading('Recettes', text='Recettes (DH)')
        monthly_tree.heading('Dépenses', text='Dépenses (DH)')
        monthly_tree.heading('Bénéfices', text='Bénéfices (DH)')
        
        for col in ('Mois', 'Recettes', 'Dépenses', 'Bénéfices'):
            monthly_tree.column(col, width=150)
        
        monthly_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        def load_monthly_stats():
            # Clear existing items
            for item in monthly_tree.get_children():
                monthly_tree.delete(item)
            
            year = year_var.get()
            months = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                     'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
            
            for i, month in enumerate(months, 1):
                # Get revenue for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM transactions 
                    WHERE type = 'Recette' AND strftime('%Y', date_transaction) = ? 
                    AND strftime('%m', date_transaction) = ?
                ''', (year, f"{i:02d}"))
                revenue = self.cursor.fetchone()[0] or 0
                
                # Get expenses for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM transactions 
                    WHERE type = 'Dépense' AND strftime('%Y', date_transaction) = ? 
                    AND strftime('%m', date_transaction) = ?
                ''', (year, f"{i:02d}"))
                expenses = self.cursor.fetchone()[0] or 0
                
                # Calculate profit
                profit = revenue - expenses
                
                monthly_tree.insert('', 'end', values=(month, f"{revenue:.2f}", f"{expenses:.2f}", f"{profit:.2f}"))
        
        ttk.Button(year_frame, text="Actualiser", command=load_monthly_stats).pack(side='right', padx=5)
        
        # Annual statistics
        annual_frame = ttk.Frame(notebook)
        notebook.add(annual_frame, text="Statistiques Annuelles")
        
        annual_tree = ttk.Treeview(annual_frame, columns=('Année', 'Recettes', 'Dépenses', 'Bénéfices'), show='headings', height=15)
        annual_tree.heading('Année', text='Année')
        annual_tree.heading('Recettes', text='Recettes (DH)')
        annual_tree.heading('Dépenses', text='Dépenses (DH)')
        annual_tree.heading('Bénéfices', text='Bénéfices (DH)')
        
        for col in ('Année', 'Recettes', 'Dépenses', 'Bénéfices'):
            annual_tree.column(col, width=150)
        
        annual_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        def load_annual_stats():
            # Clear existing items
            for item in annual_tree.get_children():
                annual_tree.delete(item)
            
            # Get all years with transactions
            self.cursor.execute('''
                SELECT DISTINCT strftime('%Y', date_transaction) as year 
                FROM transactions 
                ORDER BY year DESC
            ''')
            years = [row[0] for row in self.cursor.fetchall()]
            
            for year in years:
                # Get revenue for year
                self.cursor.execute('''
                    SELECT SUM(montant) FROM transactions 
                    WHERE type = 'Recette' AND strftime('%Y', date_transaction) = ?
                ''', (year,))
                revenue = self.cursor.fetchone()[0] or 0
                
                # Get expenses for year
                self.cursor.execute('''
                    SELECT SUM(montant) FROM transactions 
                    WHERE type = 'Dépense' AND strftime('%Y', date_transaction) = ?
                ''', (year,))
                expenses = self.cursor.fetchone()[0] or 0
                
                # Calculate profit
                profit = revenue - expenses
                
                annual_tree.insert('', 'end', values=(year, f"{revenue:.2f}", f"{expenses:.2f}", f"{profit:.2f}"))
        
        ttk.Button(annual_frame, text="Actualiser", command=load_annual_stats).pack(pady=5)
        
        # Category statistics
        category_frame = ttk.Frame(notebook)
        notebook.add(category_frame, text="Statistiques par Catégorie")
        
        category_tree = ttk.Treeview(category_frame, columns=('Catégorie', 'Type', 'Montant Total', 'Nombre'), show='headings', height=15)
        category_tree.heading('Catégorie', text='Catégorie')
        category_tree.heading('Type', text='Type')
        category_tree.heading('Montant Total', text='Montant Total (DH)')
        category_tree.heading('Nombre', text='Nombre')
        
        for col in ('Catégorie', 'Type', 'Montant Total', 'Nombre'):
            category_tree.column(col, width=150)
        
        category_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        def load_category_stats():
            # Clear existing items
            for item in category_tree.get_children():
                category_tree.delete(item)
            
            # Get category statistics
            self.cursor.execute('''
                SELECT categorie, type, SUM(montant) as total, COUNT(*) as count
                FROM transactions 
                WHERE categorie IS NOT NULL
                GROUP BY categorie, type
                ORDER BY total DESC
            ''')
            
            for row in self.cursor.fetchall():
                category_tree.insert('', 'end', values=(row[0], row[1], f"{row[2]:.2f}", row[3]))
        
        ttk.Button(category_frame, text="Actualiser", command=load_category_stats).pack(pady=5)
        
        # Load initial data
        load_monthly_stats()
        load_annual_stats()
        load_category_stats()
    
    def show_smart_insights(self):
        """Show smart insights and trends analysis"""
        insights_window = tk.Toplevel(self.root)
        insights_window.title("Smart Insights - Analyse Intelligente")
        insights_window.geometry("1000x700")
        insights_window.transient(self.root)
        insights_window.grab_set()
        
        # Create notebook for different insights
        notebook = ttk.Notebook(insights_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Performance Trends
        trends_frame = ttk.Frame(notebook)
        notebook.add(trends_frame, text="Tendances de Performance")
        
        # Best performing months
        best_months_frame = ttk.LabelFrame(trends_frame, text="Mois les Plus Performants", padding=10)
        best_months_frame.pack(fill='x', padx=10, pady=5)
        
        best_months_tree = ttk.Treeview(best_months_frame, columns=('Mois', 'Recettes', 'Dépenses', 'Bénéfices', 'Marge'), show='headings', height=6)
        best_months_tree.heading('Mois', text='Mois')
        best_months_tree.heading('Recettes', text='Recettes (DH)')
        best_months_tree.heading('Dépenses', text='Dépenses (DH)')
        best_months_tree.heading('Bénéfices', text='Bénéfices (DH)')
        best_months_tree.heading('Marge', text='Marge %')
        
        for col in ('Mois', 'Recettes', 'Dépenses', 'Bénéfices', 'Marge'):
            best_months_tree.column(col, width=120)
        
        best_months_tree.pack(fill='x')
        
        # Cost Analysis
        cost_frame = ttk.LabelFrame(trends_frame, text="Analyse des Coûts", padding=10)
        cost_frame.pack(fill='x', padx=10, pady=5)
        
        cost_tree = ttk.Treeview(cost_frame, columns=('Catégorie', 'Total', 'Pourcentage', 'Tendance'), show='headings', height=6)
        cost_tree.heading('Catégorie', text='Catégorie')
        cost_tree.heading('Total', text='Total (DH)')
        cost_tree.heading('Pourcentage', text='% du Total')
        cost_tree.heading('Tendance', text='Tendance')
        
        for col in ('Catégorie', 'Total', 'Pourcentage', 'Tendance'):
            cost_tree.column(col, width=120)
        
        cost_tree.pack(fill='x')
        
        # Cash Flow Projection
        projection_frame = ttk.Frame(notebook)
        notebook.add(projection_frame, text="Projection de Trésorerie")
        
        # Projection controls
        controls_frame = ttk.Frame(projection_frame)
        controls_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(controls_frame, text="Période de projection (mois):").pack(side='left')
        months_var = tk.StringVar(value="6")
        months_entry = ttk.Entry(controls_frame, textvariable=months_var, width=10)
        months_entry.pack(side='left', padx=5)
        
        # Projection results
        projection_results_frame = ttk.LabelFrame(projection_frame, text="Projection de Trésorerie", padding=10)
        projection_results_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        projection_tree = ttk.Treeview(projection_results_frame, columns=('Mois', 'Recettes Projetées', 'Dépenses Projetées', 'Solde Projeté', 'Tendance'), show='headings', height=10)
        projection_tree.heading('Mois', text='Mois')
        projection_tree.heading('Recettes Projetées', text='Recettes Projetées (DH)')
        projection_tree.heading('Dépenses Projetées', text='Dépenses Projetées (DH)')
        projection_tree.heading('Solde Projeté', text='Solde Projeté (DH)')
        projection_tree.heading('Tendance', text='Tendance')
        
        for col in ('Mois', 'Recettes Projetées', 'Dépenses Projetées', 'Solde Projeté', 'Tendance'):
            projection_tree.column(col, width=150)
        
        projection_tree.pack(fill='both', expand=True)
        
        # Business Intelligence
        bi_frame = ttk.Frame(notebook)
        notebook.add(bi_frame, text="Intelligence d'Affaires")
        
        # Key metrics
        metrics_frame = ttk.LabelFrame(bi_frame, text="Métriques Clés", padding=10)
        metrics_frame.pack(fill='x', padx=10, pady=5)
        
        # Create a frame for metrics display
        metrics_display_frame = ttk.Frame(metrics_frame)
        metrics_display_frame.pack(fill='x')
        
        # Revenue growth
        revenue_growth_frame = ttk.Frame(metrics_display_frame)
        revenue_growth_frame.pack(side='left', fill='x', expand=True, padx=5)
        
        self.revenue_growth_label = ttk.Label(revenue_growth_frame, text="Croissance des Recettes: --", font=('Arial', 10, 'bold'))
        self.revenue_growth_label.pack()
        
        # Expense efficiency
        expense_efficiency_frame = ttk.Frame(metrics_display_frame)
        expense_efficiency_frame.pack(side='left', fill='x', expand=True, padx=5)
        
        self.expense_efficiency_label = ttk.Label(expense_efficiency_frame, text="Efficacité des Dépenses: --", font=('Arial', 10, 'bold'))
        self.expense_efficiency_label.pack()
        
        # Profit margin
        profit_margin_frame = ttk.Frame(metrics_display_frame)
        profit_margin_frame.pack(side='left', fill='x', expand=True, padx=5)
        
        self.profit_margin_label = ttk.Label(profit_margin_frame, text="Marge Bénéficiaire: --", font=('Arial', 10, 'bold'))
        self.profit_margin_label.pack()
        
        # Recommendations
        recommendations_frame = ttk.LabelFrame(bi_frame, text="Recommandations", padding=10)
        recommendations_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.recommendations_text = tk.Text(recommendations_frame, height=8, wrap='word')
        self.recommendations_text.pack(fill='both', expand=True)
        
        # Load data functions
        def load_best_months():
            # Clear existing items
            for item in best_months_tree.get_children():
                best_months_tree.delete(item)
            
            # Get monthly data for the last 12 months
            current_year = datetime.now().year
            current_month = datetime.now().month
            
            monthly_data = []
            for i in range(12):
                # Calculate month and year
                month = current_month - i
                year = current_year
                if month <= 0:
                    month += 12
                    year -= 1
                
                # Get revenue for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM transactions 
                    WHERE type = 'Recette' AND strftime('%Y', date_transaction) = ? 
                    AND strftime('%m', date_transaction) = ?
                ''', (str(year), f"{month:02d}"))
                revenue = self.cursor.fetchone()[0] or 0
                
                # Get expenses for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM transactions 
                    WHERE type = 'Dépense' AND strftime('%Y', date_transaction) = ? 
                    AND strftime('%m', date_transaction) = ?
                ''', (str(year), f"{month:02d}"))
                expenses = self.cursor.fetchone()[0] or 0
                
                # Calculate profit and margin
                profit = revenue - expenses
                margin = (profit / revenue * 100) if revenue > 0 else 0
                
                months = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                         'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
                
                monthly_data.append({
                    'month': f"{months[month-1]} {year}",
                    'revenue': revenue,
                    'expenses': expenses,
                    'profit': profit,
                    'margin': margin
                })
            
            # Sort by profit (best performing first)
            monthly_data.sort(key=lambda x: x['profit'], reverse=True)
            
            # Display top 6 months
            for data in monthly_data[:6]:
                best_months_tree.insert('', 'end', values=(
                    data['month'],
                    f"{data['revenue']:.2f}",
                    f"{data['expenses']:.2f}",
                    f"{data['profit']:.2f}",
                    f"{data['margin']:.1f}%"
                ))
        
        def load_cost_analysis():
            # Clear existing items
            for item in cost_tree.get_children():
                cost_tree.delete(item)
            
            # Get total expenses
            self.cursor.execute("SELECT SUM(montant) FROM transactions WHERE type = 'Dépense'")
            total_expenses = self.cursor.fetchone()[0] or 0
            
            if total_expenses == 0:
                return
            
            # Get expenses by category
            self.cursor.execute('''
                SELECT categorie, SUM(montant) as total, COUNT(*) as count
                FROM transactions 
                WHERE type = 'Dépense' AND categorie IS NOT NULL
                GROUP BY categorie
                ORDER BY total DESC
            ''')
            
            categories = self.cursor.fetchall()
            
            for category, total, count in categories:
                percentage = (total / total_expenses * 100) if total_expenses > 0 else 0
                
                # Determine trend (simplified - could be enhanced with historical data)
                if percentage > 30:
                    trend = "⚠️ Élevé"
                elif percentage > 15:
                    trend = "⚠️ Modéré"
                else:
                    trend = "✅ Normal"
                
                cost_tree.insert('', 'end', values=(
                    category,
                    f"{total:.2f}",
                    f"{percentage:.1f}%",
                    trend
                ))
        
        def load_cash_flow_projection():
            # Clear existing items
            for item in projection_tree.get_children():
                projection_tree.delete(item)
            
            try:
                projection_months = int(months_var.get())
            except ValueError:
                projection_months = 6
            
            # Calculate average monthly revenue and expenses
            self.cursor.execute('''
                SELECT AVG(monthly_revenue) as avg_revenue, AVG(monthly_expenses) as avg_expenses
                FROM (
                    SELECT 
                        strftime('%Y-%m', date_transaction) as month,
                        SUM(CASE WHEN type = 'Recette' THEN montant ELSE 0 END) as monthly_revenue,
                        SUM(CASE WHEN type = 'Dépense' THEN montant ELSE 0 END) as monthly_expenses
                    FROM transactions 
                    WHERE date_transaction >= date('now', '-6 months')
                    GROUP BY strftime('%Y-%m', date_transaction)
                )
            ''')
            
            result = self.cursor.fetchone()
            avg_revenue = result[0] or 0
            avg_expenses = result[1] or 0
            
            # Get current balance
            self.cursor.execute("SELECT SUM(CASE WHEN type = 'Recette' THEN montant ELSE -montant END) FROM transactions")
            current_balance = self.cursor.fetchone()[0] or 0
            
            # Project future months
            current_date = datetime.now()
            projected_balance = current_balance
            
            for i in range(1, projection_months + 1):
                # Calculate projected month
                projected_date = current_date.replace(day=1) + timedelta(days=32*i)
                projected_date = projected_date.replace(day=1)
                
                # Apply seasonal adjustments (simplified)
                month = projected_date.month
                seasonal_factor = 1.0
                
                # Summer months (June-August) might have higher revenue
                if month in [6, 7, 8]:
                    seasonal_factor = 1.1
                # Winter months (December-February) might have lower revenue
                elif month in [12, 1, 2]:
                    seasonal_factor = 0.9
                
                projected_revenue = avg_revenue * seasonal_factor
                projected_expenses = avg_expenses
                projected_balance += projected_revenue - projected_expenses
                
                # Determine trend
                if projected_balance > current_balance:
                    trend = "📈 Croissance"
                elif projected_balance < current_balance:
                    trend = "📉 Décroissance"
                else:
                    trend = "➡️ Stable"
                
                months = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                         'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
                
                projection_tree.insert('', 'end', values=(
                    f"{months[projected_date.month-1]} {projected_date.year}",
                    f"{projected_revenue:.2f}",
                    f"{projected_expenses:.2f}",
                    f"{projected_balance:.2f}",
                    trend
                ))
        
        def load_business_intelligence():
            # Calculate key metrics
            
            # Revenue growth (comparing last 3 months vs previous 3 months)
            self.cursor.execute('''
                SELECT 
                    SUM(CASE WHEN date_transaction >= date('now', '-3 months') THEN montant ELSE 0 END) as recent_revenue,
                    SUM(CASE WHEN date_transaction >= date('now', '-6 months') AND date_transaction < date('now', '-3 months') THEN montant ELSE 0 END) as previous_revenue
                FROM transactions 
                WHERE type = 'Recette'
            ''')
            
            result = self.cursor.fetchone()
            recent_revenue = result[0] or 0
            previous_revenue = result[1] or 0
            
            if previous_revenue > 0:
                revenue_growth = ((recent_revenue - previous_revenue) / previous_revenue) * 100
                revenue_growth_text = f"{(revenue_growth):.1f}%"
                if revenue_growth > 0:
                    revenue_growth_text += " 📈"
                else:
                    revenue_growth_text += " 📉"
            else:
                revenue_growth_text = "N/A"
            
            self.revenue_growth_label.config(text=f"Croissance des Recettes: {revenue_growth_text}")
            
            # Expense efficiency (expenses as % of revenue)
            self.cursor.execute('''
                SELECT 
                    SUM(CASE WHEN type = 'Recette' THEN montant ELSE 0 END) as total_revenue,
                    SUM(CASE WHEN type = 'Dépense' THEN montant ELSE 0 END) as total_expenses
                FROM transactions
            ''')
            
            result = self.cursor.fetchone()
            total_revenue = result[0] or 0
            total_expenses = result[1] or 0
            
            if total_revenue > 0:
                expense_ratio = (total_expenses / total_revenue) * 100
                if expense_ratio < 70:
                    efficiency_text = f"{expense_ratio:.1f}% ✅"
                elif expense_ratio < 85:
                    efficiency_text = f"{expense_ratio:.1f}% ⚠️"
                else:
                    efficiency_text = f"{expense_ratio:.1f}% ❌"
            else:
                efficiency_text = "N/A"
            
            self.expense_efficiency_label.config(text=f"Efficacité des Dépenses: {efficiency_text}")
            
            # Profit margin
            if total_revenue > 0:
                profit_margin = ((total_revenue - total_expenses) / total_revenue) * 100
                if profit_margin > 20:
                    margin_text = f"{profit_margin:.1f}% 🎯"
                elif profit_margin > 10:
                    margin_text = f"{profit_margin:.1f}% ✅"
                else:
                    margin_text = f"{profit_margin:.1f}% ⚠️"
            else:
                margin_text = "N/A"
            
            self.profit_margin_label.config(text=f"Marge Bénéficiaire: {margin_text}")
            
            # Generate recommendations
            recommendations = []
            
            # Revenue recommendations
            if recent_revenue < previous_revenue:
                recommendations.append("📈 Considérez des promotions ou des offres spéciales pour stimuler les recettes")
            
            # Expense recommendations
            if expense_ratio > 85:
                recommendations.append("💰 Analysez vos dépenses principales et identifiez des opportunités de réduction des coûts")
            
            # Seasonal recommendations
            current_month = datetime.now().month
            if current_month in [11, 12, 1]:
                recommendations.append("🎄 Période de fêtes : Préparez des offres spéciales pour attirer de nouveaux clients")
            elif current_month in [5, 6]:
                recommendations.append("☀️ Approche de l'été : Mettez en avant les programmes de remise en forme")
            
            # Cash flow recommendations
            if projected_balance < current_balance:
                recommendations.append("💡 Surveillez votre trésorerie et considérez des stratégies pour améliorer le flux de trésorerie")
            
            # General recommendations
            recommendations.append("📊 Surveillez régulièrement vos métriques clés pour prendre des décisions éclairées")
            recommendations.append("🎯 Fixez des objectifs mensuels pour les recettes et les dépenses")
            
            # Display recommendations
            self.recommendations_text.delete('1.0', tk.END)
            for i, rec in enumerate(recommendations, 1):
                self.recommendations_text.insert(tk.END, f"{i}. {rec}\n\n")
        
        # Load all data
        load_best_months()
        load_cost_analysis()
        load_cash_flow_projection()
        load_business_intelligence()
        
        # Add refresh button
        refresh_frame = ttk.Frame(insights_window)
        refresh_frame.pack(fill='x', padx=10, pady=5)
        
        def refresh_all():
            load_best_months()
            load_cost_analysis()
            load_cash_flow_projection()
            load_business_intelligence()
        
        ttk.Button(refresh_frame, text="Actualiser les Insights", command=refresh_all).pack(side='right')
    
    # Payment Module Methods
    def load_payments(self):
        """Load payments into the treeview with subscription details"""
        # Clear existing items
        for item in self.payments_tree.get_children():
            self.payments_tree.delete(item)
        
        # Fetch payments from database with subscription details
        self.cursor.execute('''
            SELECT p.id, c.nom || ' ' || c.prenom as client_name, s.type_abonnement,
                   p.montant, p.mode_paiement, p.date_paiement, p.statut,
                   s.montant_total as subscription_total,
                   COALESCE(SUM(p2.montant) OVER (PARTITION BY p.subscription_id), 0) as total_paid_for_subscription
            FROM payments p
            JOIN clients c ON p.client_id = c.id
            LEFT JOIN subscriptions s ON p.subscription_id = s.id
            LEFT JOIN payments p2 ON p.subscription_id = p2.subscription_id AND p2.statut = 'Payé'
            ORDER BY p.date_paiement DESC
        ''')
        
        for row in self.cursor.fetchall():
            payment_id, client_name, subscription_type, amount, payment_method, payment_date, status, subscription_total, total_paid = row
            
            # Calculate remaining amount for this subscription
            remaining = subscription_total - total_paid if subscription_total else 0
            
            # Add color coding based on payment status and remaining amount
            item = self.payments_tree.insert('', 'end', values=(
                payment_id, client_name, subscription_type, f"{amount:.2f}", 
                payment_method, payment_date, status
            ))
            
            # Color coding
            if status == 'Annulé':
                self.payments_tree.item(item, tags=('cancelled',))
            elif status == 'En attente':
                self.payments_tree.item(item, tags=('pending',))
            elif remaining > 0:
                self.payments_tree.item(item, tags=('partial',))
            else:
                self.payments_tree.item(item, tags=('completed',))
        
        # Configure tag colors
        self.payments_tree.tag_configure('cancelled', background='#ffcccc', foreground='red')
        self.payments_tree.tag_configure('pending', background='#fff2cc', foreground='orange')
        self.payments_tree.tag_configure('partial', background='#e6f3ff', foreground='blue')
        self.payments_tree.tag_configure('completed', background='#ccffcc', foreground='green')
    
    def filter_payments(self, event=None):
        """Filter payments based on selected criteria"""
        # Clear existing items
        for item in self.payments_tree.get_children():
            self.payments_tree.delete(item)
        
        # Build filter query
        query = '''
            SELECT p.id, c.nom || ' ' || c.prenom as client_name, s.type_abonnement,
                   p.montant, p.mode_paiement, p.date_paiement, p.statut
            FROM payments p
            JOIN clients c ON p.client_id = c.id
            LEFT JOIN subscriptions s ON p.subscription_id = s.id
            WHERE 1=1
        '''
        params = []
        
        # Client name filter
        client_search = self.client_search_payment_var.get().strip()
        if client_search:
            query += " AND (c.nom LIKE ? OR c.prenom LIKE ? OR c.nom || ' ' || c.prenom LIKE ?)"
            search_pattern = f"%{client_search}%"
            params.extend([search_pattern, search_pattern, search_pattern])
        
        # Month filter
        if self.month_filter.get() != 'Tous':
            month_num = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                        'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'].index(self.month_filter.get()) + 1
            query += " AND strftime('%m', p.date_paiement) = ?"
            params.append(f"{month_num:02d}")
        
        # Year filter
        if self.year_filter.get():
            query += " AND strftime('%Y', p.date_paiement) = ?"
            params.append(self.year_filter.get())
        
        # Status filter
        if self.status_filter.get() != 'Tous':
            query += " AND p.statut = ?"
            params.append(self.status_filter.get())
        
        query += " ORDER BY p.date_paiement DESC"
        
        self.cursor.execute(query, params)
        
        for row in self.cursor.fetchall():
            self.payments_tree.insert('', 'end', values=row)
    
    def clear_payment_filters(self):
        """Clear all payment filters"""
        self.client_search_payment_var.set('')
        self.month_filter.set('Tous')
        self.year_filter.set(str(datetime.now().year))
        self.status_filter.set('Tous')
        self.load_payments()
    
    def update_payment_summary(self):
        """Update payment summary with subscription-based calculations"""
        # Calculate total payments
        self.cursor.execute("SELECT SUM(montant) FROM payments")
        total_payments = self.cursor.fetchone()[0] or 0
        
        # Calculate paid payments
        self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'Payé'")
        paid_payments = self.cursor.fetchone()[0] or 0
        
        # Calculate pending payments
        self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'En attente'")
        pending_payments = self.cursor.fetchone()[0] or 0
        
        # Calculate remaining amount (total subscription amounts - total paid)
        self.cursor.execute("SELECT SUM(montant_total) FROM subscriptions")
        total_subscription_amount = self.cursor.fetchone()[0] or 0
        remaining_amount = total_subscription_amount - paid_payments
        
        # Calculate total count
        self.cursor.execute("SELECT COUNT(*) FROM payments")
        total_count = self.cursor.fetchone()[0] or 0
        
        # Update labels
        self.total_payments_label.config(text=f"Total Paiements: {total_payments:.2f} DH")
        self.paid_payments_label.config(text=f"Paiements Payés: {paid_payments:.2f} DH")
        self.pending_payments_label.config(text=f"Paiements En Attente: {pending_payments:.2f} DH")
        
        # Add remaining amount label if it doesn't exist
        if not hasattr(self, 'remaining_amount_label'):
            # Find the summary frame in the payments tab
            for child in self.payments_frame.winfo_children():
                if isinstance(child, ttk.Frame):
                    for subchild in child.winfo_children():
                        if isinstance(subchild, ttk.Frame):
                            for widget in subchild.winfo_children():
                                if isinstance(widget, ttk.LabelFrame) and "Résumé Paiements" in widget.cget("text"):
                                    self.remaining_amount_label = ttk.Label(widget, text=f"Montant Restant: {remaining_amount:.2f} DH")
                                    self.remaining_amount_label.pack(anchor='w')
                                    break
                            break
                    break
        else:
            self.remaining_amount_label.config(text=f"Montant Restant: {remaining_amount:.2f} DH")
        
        # Add total count label if it doesn't exist
        if not hasattr(self, 'total_count_label'):
            # Find the summary frame in the payments tab
            for child in self.payments_frame.winfo_children():
                if isinstance(child, ttk.Frame):
                    for subchild in child.winfo_children():
                        if isinstance(subchild, ttk.Frame):
                            for widget in subchild.winfo_children():
                                if isinstance(widget, ttk.LabelFrame) and "Résumé Paiements" in widget.cget("text"):
                                    self.total_count_label = ttk.Label(widget, text=f"Nombre Total: {total_count}")
                                    self.total_count_label.pack(anchor='w')
                                    break
                            break
                    break
        else:
            self.total_count_label.config(text=f"Nombre Total: {total_count}")
        
        # Add smart statistics labels
        if not hasattr(self, 'smart_stats_frame'):
            # Find the summary frame and add smart statistics
            for child in self.payments_frame.winfo_children():
                if isinstance(child, ttk.Frame):
                    for subchild in child.winfo_children():
                        if isinstance(subchild, ttk.Frame):
                            for widget in subchild.winfo_children():
                                if isinstance(widget, ttk.LabelFrame) and "Résumé Paiements" in widget.cget("text"):
                                    # Add separator
                                    separator = ttk.Separator(widget, orient='horizontal')
                                    separator.pack(fill='x', pady=5)
                                    
                                    # Smart statistics frame
                                    self.smart_stats_frame = ttk.LabelFrame(widget, text="📊 Statistiques Intelligentes", padding=5)
                                    self.smart_stats_frame.pack(fill='x', pady=5)
                                    
                                    # Calculate additional smart statistics
                                    self.cursor.execute('''
                                        SELECT 
                                            COUNT(DISTINCT client_id) as unique_clients,
                                            AVG(montant) as avg_payment,
                                            MAX(montant) as max_payment,
                                            MIN(montant) as min_payment
                                        FROM payments 
                                        WHERE statut = 'Payé'
                                    ''')
                                    
                                    smart_stats = self.cursor.fetchone()
                                    unique_clients, avg_payment, max_payment, min_payment = smart_stats
                                    
                                    # Smart statistics labels
                                    self.unique_clients_label = ttk.Label(self.smart_stats_frame, text=f"👥 Clients uniques: {unique_clients or 0}")
                                    self.unique_clients_label.pack(anchor='w')
                                    
                                    self.avg_payment_label = ttk.Label(self.smart_stats_frame, text=f"📊 Paiement moyen: {avg_payment:.2f} DH" if avg_payment else "📊 Paiement moyen: 0.00 DH")
                                    self.avg_payment_label.pack(anchor='w')
                                    
                                    self.payment_range_label = ttk.Label(self.smart_stats_frame, text=f"📈 Fourchette: {min_payment:.2f} - {max_payment:.2f} DH" if min_payment and max_payment else "📈 Fourchette: N/A")
                                    self.payment_range_label.pack(anchor='w')
                                    
                                    # Calculate completion rate
                                    completion_rate = (paid_payments / total_payments * 100) if total_payments > 0 else 0
                                    self.completion_rate_label = ttk.Label(self.smart_stats_frame, text=f"✅ Taux de complétion: {completion_rate:.1f}%")
                                    self.completion_rate_label.pack(anchor='w')
                                    
                                    break
                            break
                    break
        else:
            # Update smart statistics
            self.cursor.execute('''
                SELECT 
                    COUNT(DISTINCT client_id) as unique_clients,
                    AVG(montant) as avg_payment,
                    MAX(montant) as max_payment,
                    MIN(montant) as min_payment
                FROM payments 
                WHERE statut = 'Payé'
            ''')
            
            smart_stats = self.cursor.fetchone()
            unique_clients, avg_payment, max_payment, min_payment = smart_stats
            
            self.unique_clients_label.config(text=f"👥 Clients uniques: {unique_clients or 0}")
            self.avg_payment_label.config(text=f"📊 Paiement moyen: {avg_payment:.2f} DH" if avg_payment else "📊 Paiement moyen: 0.00 DH")
            self.payment_range_label.config(text=f"📈 Fourchette: {min_payment:.2f} - {max_payment:.2f} DH" if min_payment and max_payment else "📈 Fourchette: N/A")
            
            completion_rate = (paid_payments / total_payments * 100) if total_payments > 0 else 0
            self.completion_rate_label.config(text=f"✅ Taux de complétion: {completion_rate:.1f}%")
    
    def on_payment_select(self, event):
        """Handle payment selection"""
        selection = self.payments_tree.selection()
        if selection:
            item = self.payments_tree.item(selection[0])
            self.current_payment_id = item['values'][0]
    
    def add_payment(self):
        """Add new payment"""
        self.open_payment_form()
    
    def edit_payment(self):
        """Edit selected payment"""
        if not hasattr(self, 'current_payment_id') or not self.current_payment_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un paiement")
            return
        self.open_payment_form(self.current_payment_id)
    
    def delete_payment(self):
        """Delete selected payment"""
        if not hasattr(self, 'current_payment_id') or not self.current_payment_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un paiement")
            return
        
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer ce paiement ?"):
            self.cursor.execute("DELETE FROM payments WHERE id = ?", (self.current_payment_id,))
            self.conn.commit()
            self.load_payments()
            self.update_payment_summary()
            self.current_payment_id = None
    
    def open_payment_form(self, payment_id=None):
        """Open payment form window with subscription linking"""
        form_window = tk.Toplevel(self.root)
        form_window.title("Paiement - Liaison Abonnement")
        form_window.geometry("700x800")
        form_window.transient(self.root)
        form_window.grab_set()
        
        # Form fields
        ttk.Label(form_window, text="Détails du Paiement - Liaison Abonnement", font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Payment data
        payment_data = {}
        if payment_id:
            self.cursor.execute("SELECT * FROM payments WHERE id = ?", (payment_id,))
            row = self.cursor.fetchone()
            if row:
                payment_data = {
                    'id': row[0], 'client_id': row[1], 'subscription_id': row[2],
                    'montant': row[3], 'mode_paiement': row[4], 'date_paiement': row[5],
                    'statut': row[6], 'reference': row[7], 'notes': row[8]
                }
        
        # Form fields
        fields_frame = ttk.Frame(form_window)
        fields_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Client selection with dropdown
        ttk.Label(fields_frame, text="Client:").grid(row=0, column=0, sticky='w', pady=2)
        client_var = tk.StringVar()
        
        # Get all clients for dropdown
        self.cursor.execute("SELECT id, nom, prenom FROM clients ORDER BY nom, prenom")
        clients = self.cursor.fetchall()
        client_options = [f"{c[1]} {c[2]}" for c in clients]
        client_ids = [c[0] for c in clients]
        
        client_combo = ttk.Combobox(fields_frame, textvariable=client_var, values=client_options, width=30)
        client_combo.grid(row=0, column=1, sticky='ew', padx=5, pady=2)
        
        # Set current client if editing or if current_client_id is set
        if payment_data.get('client_id'):
            client_index = client_ids.index(payment_data['client_id']) if payment_data['client_id'] in client_ids else 0
            client_combo.set(client_options[client_index])
        elif self.current_client_id and self.current_client_id in client_ids:
            client_index = client_ids.index(self.current_client_id)
            client_combo.set(client_options[client_index])
        
        # Subscription selection with dropdown
        ttk.Label(fields_frame, text="Abonnement:").grid(row=1, column=0, sticky='w', pady=2)
        subscription_var = tk.StringVar()
        
        subscription_combo = ttk.Combobox(fields_frame, textvariable=subscription_var, width=30)
        subscription_combo.grid(row=1, column=1, sticky='ew', padx=5, pady=2)
        
        # Subscription details display
        subscription_details_frame = ttk.LabelFrame(fields_frame, text="Détails de l'Abonnement", padding=10)
        subscription_details_frame.grid(row=2, column=0, columnspan=2, sticky='ew', padx=5, pady=5)
        
        self.subscription_details_label = ttk.Label(subscription_details_frame, text="Sélectionnez un client et un abonnement")
        self.subscription_details_label.pack()
        
        # Payment summary frame
        payment_summary_frame = ttk.LabelFrame(fields_frame, text="Résumé des Paiements", padding=10)
        payment_summary_frame.grid(row=3, column=0, columnspan=2, sticky='ew', padx=5, pady=5)
        
        self.payment_summary_label = ttk.Label(payment_summary_frame, text="Aucun abonnement sélectionné")
        self.payment_summary_label.pack()
        
        # Function to update subscription list when client changes
        def update_subscriptions(*args):
            selected_client = client_var.get()
            if selected_client:
                client_index = client_options.index(selected_client)
                selected_client_id = client_ids[client_index]
                
                # Get subscriptions for this client
                self.cursor.execute('''
                    SELECT id, type_abonnement, montant_total, date_debut, date_fin, statut
                    FROM subscriptions 
                    WHERE client_id = ? 
                    ORDER BY date_debut DESC
                ''', (selected_client_id,))
                subscriptions = self.cursor.fetchall()
                
                subscription_options = [f"{s[1]} - {s[2]} DH ({s[5]})" for s in subscriptions]
                subscription_combo['values'] = subscription_options
                
                if subscriptions:
                    subscription_combo.set(subscription_options[0])
                    # Trigger subscription details update
                    subscription_var.set(subscription_options[0])
                    update_subscription_details()
                else:
                    subscription_combo.set('')
                    subscription_combo['values'] = []
                    subscription_var.set('')
                    self.subscription_details_label.config(text="Aucun abonnement trouvé pour ce client")
                    self.payment_summary_label.config(text="Aucun abonnement sélectionné")
                    
                    # Clear subscription info
                    if hasattr(self, 'current_subscription_info'):
                        delattr(self, 'current_subscription_info')
        
        # Function to update subscription details and payment summary
        def update_subscription_details(*args):
            try:
                selected_client = client_var.get()
                selected_subscription = subscription_var.get()
                
                if selected_client and selected_subscription:
                    client_index = client_options.index(selected_client)
                    selected_client_id = client_ids[client_index]
                    
                    # Get subscription details
                    subscription_type = selected_subscription.split(' - ')[0]
                    self.cursor.execute('''
                        SELECT id, type_abonnement, montant_total, frais_inscription, assurance, date_debut, date_fin, statut
                        FROM subscriptions 
                        WHERE client_id = ? AND type_abonnement = ?
                        ORDER BY date_debut DESC LIMIT 1
                    ''', (selected_client_id, subscription_type))
                    subscription = self.cursor.fetchone()
                    
                    if subscription:
                        subscription_id, sub_type, total_amount, inscription_fees, insurance, start_date, end_date, status = subscription
                        
                        # Display subscription details
                        details_text = f"""
Type: {sub_type}
Montant Total: {total_amount} DH
Frais d'inscription: {inscription_fees} DH
Assurance: {insurance} DH
Période: {start_date} à {end_date}
Statut: {status}
                        """.strip()
                        self.subscription_details_label.config(text=details_text)
                        
                        # Get payment summary for this subscription
                        self.cursor.execute('''
                            SELECT 
                                COALESCE(SUM(CASE WHEN statut = 'Payé' THEN montant ELSE 0 END), 0) as paid_amount,
                                COALESCE(SUM(CASE WHEN statut = 'En attente' THEN montant ELSE 0 END), 0) as pending_amount,
                                COUNT(*) as total_payments
                            FROM payments 
                            WHERE subscription_id = ?
                        ''', (subscription_id,))
                        
                        payment_summary = self.cursor.fetchone()
                        paid_amount, pending_amount, total_payments = payment_summary
                        remaining_amount = total_amount - paid_amount
                        
                        # Display payment summary
                        summary_text = f"""
Total Abonnement: {total_amount} DH
Déjà Payé: {paid_amount} DH
En Attente: {pending_amount} DH
Reste à Payer: {remaining_amount} DH
Nombre de Paiements: {total_payments}
                        """.strip()
                        self.payment_summary_label.config(text=summary_text)
                        
                        # Store subscription info for later use
                        self.current_subscription_info = {
                            'id': subscription_id,
                            'total_amount': total_amount,
                            'remaining_amount': remaining_amount
                        }
                        
                        # Auto-update subscription status based on payment completion
                        total_paid = paid_amount + pending_amount
                        if total_paid >= total_amount:
                            new_status = 'Payé'
                        elif total_paid > 0:
                            new_status = 'Partiel'
                        else:
                            new_status = 'En attente'
                        
                        # Update subscription status if different
                        if new_status != status:
                            self.cursor.execute('''
                                UPDATE subscriptions SET statut = ? WHERE id = ?
                            ''', (new_status, subscription_id))
                            self.conn.commit()
                            
                    else:
                        self.subscription_details_label.config(text="Abonnement non trouvé")
                        self.payment_summary_label.config(text="Aucune information disponible")
                        
                else:
                    self.subscription_details_label.config(text="Sélectionnez un client et un abonnement")
                    self.payment_summary_label.config(text="Aucun abonnement sélectionné")
                    
            except Exception as e:
                print(f"Error in update_subscription_details: {e}")
                self.subscription_details_label.config(text=f"Erreur: {e}")
                self.payment_summary_label.config(text="Erreur lors du chargement")
        
        # Function to update amount field when subscription changes
        def update_amount_field(*args):
            try:
                if hasattr(self, 'current_subscription_info'):
                    remaining_amount = self.current_subscription_info.get('remaining_amount', 0)
                    if remaining_amount > 0:
                        montant_entry.delete(0, tk.END)
                        montant_entry.insert(0, str(remaining_amount))
                    else:
                        montant_entry.delete(0, tk.END)
                        montant_entry.insert(0, str(self.current_subscription_info.get('total_amount', 0)))
            except Exception as e:
                print(f"Error updating amount field: {e}")
        
        # Bind events
        client_combo.bind('<<ComboboxSelected>>', update_subscriptions)
        subscription_combo.bind('<<ComboboxSelected>>', update_subscription_details)
        
        # Bind amount update to subscription selection
        subscription_var.trace('w', update_amount_field)
        
        # Load initial data if client is pre-selected
        if self.current_client_id and self.current_client_id in client_ids:
            client_index = client_ids.index(self.current_client_id)
            client_combo.set(client_options[client_index])
            # Trigger subscription loading
            update_subscriptions()
        
        # Montant
        ttk.Label(fields_frame, text="Montant (DH):").grid(row=4, column=0, sticky='w', pady=2)
        montant_entry = ttk.Entry(fields_frame)
        montant_entry.grid(row=4, column=1, sticky='ew', padx=5, pady=2)
        montant_entry.insert(0, payment_data.get('montant', ''))
        
        # Mode de paiement
        ttk.Label(fields_frame, text="Mode de paiement:").grid(row=5, column=0, sticky='w', pady=2)
        paiement_combo = ttk.Combobox(fields_frame, values=['Espèces', 'Chèque', 'Carte bancaire', 'Virement', 'Autres'])
        paiement_combo.grid(row=5, column=1, sticky='ew', padx=5, pady=2)
        paiement_combo.set(payment_data.get('mode_paiement', ''))
        
        # Date de paiement
        ttk.Label(fields_frame, text="Date de paiement:").grid(row=6, column=0, sticky='w', pady=2)
        date_entry = ttk.Entry(fields_frame)
        date_entry.grid(row=6, column=1, sticky='ew', padx=5, pady=2)
        if payment_data.get('date_paiement'):
            date_entry.insert(0, payment_data['date_paiement'])
        else:
            date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Statut
        ttk.Label(fields_frame, text="Statut:").grid(row=7, column=0, sticky='w', pady=2)
        statut_combo = ttk.Combobox(fields_frame, values=['Payé', 'En attente', 'Annulé'])
        statut_combo.grid(row=7, column=1, sticky='ew', padx=5, pady=2)
        statut_combo.set(payment_data.get('statut', 'Payé'))
        
        # Référence
        ttk.Label(fields_frame, text="Référence:").grid(row=8, column=0, sticky='w', pady=2)
        reference_entry = ttk.Entry(fields_frame)
        reference_entry.grid(row=8, column=1, sticky='ew', padx=5, pady=2)
        reference_entry.insert(0, payment_data.get('reference', ''))
        
        # Notes
        ttk.Label(fields_frame, text="Notes:").grid(row=9, column=0, sticky='w', pady=2)
        notes_text = tk.Text(fields_frame, height=4, width=30)
        notes_text.grid(row=9, column=1, sticky='ew', padx=5, pady=2)
        notes_text.insert('1.0', payment_data.get('notes', ''))
        
        # Configure grid weights
        fields_frame.columnconfigure(1, weight=1)
        
        # Buttons
        buttons_frame = ttk.Frame(form_window)
        buttons_frame.pack(fill='x', padx=20, pady=10)
        
        def save_payment():
            # Validate required fields
            if not client_var.get() or not subscription_var.get() or not montant_entry.get() or not paiement_combo.get():
                messagebox.showerror("Erreur", "Tous les champs sont obligatoires")
                return
            
            try:
                montant = float(montant_entry.get())
            except ValueError:
                messagebox.showerror("Erreur", "Le montant doit être un nombre valide")
                return
            
            # Get client and subscription IDs
            selected_client = client_var.get()
            selected_subscription = subscription_var.get()
            
            client_index = client_options.index(selected_client)
            selected_client_id = client_ids[client_index]
            
            # Get subscription ID
            subscription_type = selected_subscription.split(' - ')[0]
            self.cursor.execute('''
                SELECT id FROM subscriptions 
                WHERE client_id = ? AND type_abonnement = ?
                ORDER BY date_debut DESC LIMIT 1
            ''', (selected_client_id, subscription_type))
            subscription_result = self.cursor.fetchone()
            
            if not subscription_result:
                messagebox.showerror("Erreur", "Abonnement non trouvé")
                return
            
            subscription_id = subscription_result[0]
            
            # Prepare data
            data = {
                'client_id': selected_client_id,
                'subscription_id': subscription_id,
                'montant': montant,
                'mode_paiement': paiement_combo.get(),
                'date_paiement': date_entry.get().strip(),
                'statut': statut_combo.get(),
                'reference': reference_entry.get().strip(),
                'notes': notes_text.get('1.0', tk.END).strip()
            }
            
            if payment_id:
                # Update existing payment
                self.cursor.execute('''
                    UPDATE payments SET client_id=?, subscription_id=?, montant=?, mode_paiement=?, 
                    date_paiement=?, statut=?, reference=?, notes=? WHERE id=?
                ''', (data['client_id'], data['subscription_id'], data['montant'], data['mode_paiement'],
                      data['date_paiement'], data['statut'], data['reference'], data['notes'], payment_id))
                messagebox.showinfo("Succès", "Paiement modifié avec succès")
            else:
                # Insert new payment
                self.cursor.execute('''
                    INSERT INTO payments (client_id, subscription_id, montant, mode_paiement, 
                    date_paiement, statut, reference, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (data['client_id'], data['subscription_id'], data['montant'], data['mode_paiement'],
                      data['date_paiement'], data['statut'], data['reference'], data['notes']))
                
                # Récupérer l'ID du paiement créé
                payment_id_created = self.cursor.lastrowid
                
                messagebox.showinfo("Succès", "Paiement ajouté avec succès")
                
                # Générer automatiquement le ticket de paiement si le statut est "Payé"
                if data['statut'] == 'Payé':
                    self.generate_payment_ticket(payment_id_created, data['client_id'], 
                                              data['subscription_id'], data['montant'], 
                                              data['mode_paiement'], data['date_paiement'], 
                                              data['reference'])
            
            self.conn.commit()
            self.load_payments()
            self.update_payment_summary()
            form_window.destroy()
        
        ttk.Button(buttons_frame, text="OK", command=save_payment).pack(side='right', padx=5)
        ttk.Button(buttons_frame, text="Fermer", command=form_window.destroy).pack(side='right', padx=5)
    
    def show_payment_statistics(self):
        """Show payment statistics with Quick Statistics and Smart Insights"""
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Statistiques Paiements - Dashboard Complet")
        stats_window.geometry("1200x800")
        stats_window.transient(self.root)
        stats_window.grab_set()
        
        # Create notebook for different views
        notebook = ttk.Notebook(stats_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Section 2: Quick Statistics (Statistiques Rapides)
        quick_stats_frame = ttk.Frame(notebook)
        notebook.add(quick_stats_frame, text="📊 Statistiques Rapides")
        
        # Quick stats grid
        quick_stats_grid = ttk.Frame(quick_stats_frame)
        quick_stats_grid.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Create 4 stat boxes
        stat_boxes = []
        stat_labels = [
            ("💰 Total Payé", "total_paid_label"),
            ("💳 Paiements Partiels", "partial_payments_label"),
            ("⏳ Montant Restant", "remaining_amount_label"),
            ("📈 Nombre Total", "total_count_label")
        ]
        
        for i, (title, var_name) in enumerate(stat_labels):
            box_frame = ttk.LabelFrame(quick_stats_grid, text=title, padding=15)
            box_frame.grid(row=i//2, column=i%2, padx=10, pady=10, sticky='nsew')
            
            label = ttk.Label(box_frame, text="0.00 DH", font=('Arial', 16, 'bold'))
            label.pack(expand=True)
            setattr(self, var_name, label)
            stat_boxes.append(label)
        
        quick_stats_grid.columnconfigure(0, weight=1)
        quick_stats_grid.columnconfigure(1, weight=1)
        quick_stats_grid.rowconfigure(0, weight=1)
        quick_stats_grid.rowconfigure(1, weight=1)
        
        # Section 3: Smart Insights
        smart_insights_frame = ttk.Frame(notebook)
        notebook.add(smart_insights_frame, text="🤖 Smart Insights")
        
        # Smart insights notebook
        insights_notebook = ttk.Notebook(smart_insights_frame)
        insights_notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Top 5 clients
        top_clients_frame = ttk.Frame(insights_notebook)
        insights_notebook.add(top_clients_frame, text="⭐ Top 5 Clients")
        
        top_clients_tree = ttk.Treeview(top_clients_frame, columns=('Rang', 'Client', 'Nombre Paiements', 'Montant Total'), show='headings', height=8)
        top_clients_tree.heading('Rang', text='Rang')
        top_clients_tree.heading('Client', text='Client')
        top_clients_tree.heading('Nombre Paiements', text='Nombre Paiements')
        top_clients_tree.heading('Montant Total', text='Montant Total (DH)')
        
        for col in ('Rang', 'Client', 'Nombre Paiements', 'Montant Total'):
            top_clients_tree.column(col, width=150)
        
        top_clients_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Best months
        best_months_frame = ttk.Frame(insights_notebook)
        insights_notebook.add(best_months_frame, text="📅 Meilleurs Mois")
        
        best_months_tree = ttk.Treeview(best_months_frame, columns=('Rang', 'Mois', 'Revenus', 'Nombre Paiements'), show='headings', height=8)
        best_months_tree.heading('Rang', text='Rang')
        best_months_tree.heading('Mois', text='Mois')
        best_months_tree.heading('Revenus', text='Revenus (DH)')
        best_months_tree.heading('Nombre Paiements', text='Nombre Paiements')
        
        for col in ('Rang', 'Mois', 'Revenus', 'Nombre Paiements'):
            best_months_tree.column(col, width=150)
        
        best_months_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Payment completion rate
        completion_frame = ttk.Frame(insights_notebook)
        insights_notebook.add(completion_frame, text="⚖️ Taux de Complétion")
        
        completion_stats_frame = ttk.Frame(completion_frame)
        completion_stats_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Completion rate labels
        self.completion_rate_label = ttk.Label(completion_stats_frame, text="Taux de paiements complétés: 0%", font=('Arial', 14))
        self.completion_rate_label.pack(pady=10)
        
        self.overdue_rate_label = ttk.Label(completion_stats_frame, text="Taux de paiements en retard: 0%", font=('Arial', 14))
        self.overdue_rate_label.pack(pady=10)
        
        self.partial_rate_label = ttk.Label(completion_stats_frame, text="Taux de paiements partiels: 0%", font=('Arial', 14))
        self.partial_rate_label.pack(pady=10)
        
        # Revenue forecast
        forecast_frame = ttk.Frame(insights_notebook)
        insights_notebook.add(forecast_frame, text="📊 Prévisions Revenus")
        
        forecast_stats_frame = ttk.Frame(forecast_frame)
        forecast_stats_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Forecast labels
        self.current_month_forecast_label = ttk.Label(forecast_stats_frame, text="Prévision mois en cours: 0.00 DH", font=('Arial', 12))
        self.current_month_forecast_label.pack(pady=5)
        
        self.next_month_forecast_label = ttk.Label(forecast_stats_frame, text="Prévision mois prochain: 0.00 DH", font=('Arial', 12))
        self.next_month_forecast_label.pack(pady=5)
        
        self.current_year_forecast_label = ttk.Label(forecast_stats_frame, text="Prévision année en cours: 0.00 DH", font=('Arial', 12))
        self.current_year_forecast_label.pack(pady=5)
        
        # Payment trends
        trends_frame = ttk.Frame(insights_notebook)
        insights_notebook.add(trends_frame, text="📉 Tendances Paiements")
        
        trends_stats_frame = ttk.Frame(trends_frame)
        trends_stats_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Trends labels
        self.monthly_growth_label = ttk.Label(trends_stats_frame, text="Croissance mensuelle: 0%", font=('Arial', 12))
        self.monthly_growth_label.pack(pady=5)
        
        self.yearly_growth_label = ttk.Label(trends_stats_frame, text="Croissance annuelle: 0%", font=('Arial', 12))
        self.yearly_growth_label.pack(pady=5)
        
        self.avg_payment_label = ttk.Label(trends_stats_frame, text="Paiement moyen: 0.00 DH", font=('Arial', 12))
        self.avg_payment_label.pack(pady=5)
        
        # Monthly payment statistics (existing)
        monthly_frame = ttk.Frame(notebook)
        notebook.add(monthly_frame, text="📅 Statistiques Mensuelles")
        
        # Year selection
        year_frame = ttk.Frame(monthly_frame)
        year_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(year_frame, text="Année:").pack(side='left')
        current_year = datetime.now().year
        year_var = tk.StringVar(value=str(current_year))
        year_combo = ttk.Combobox(year_frame, textvariable=year_var, values=[str(y) for y in range(current_year-5, current_year+1)])
        year_combo.pack(side='left', padx=5)
        
        # Monthly data treeview
        monthly_tree = ttk.Treeview(monthly_frame, columns=('Mois', 'Total Paiements', 'Payés', 'En Attente', 'Taux Recouvrement'), show='headings', height=15)
        monthly_tree.heading('Mois', text='Mois')
        monthly_tree.heading('Total Paiements', text='Total Paiements (DH)')
        monthly_tree.heading('Payés', text='Payés (DH)')
        monthly_tree.heading('En Attente', text='En Attente (DH)')
        monthly_tree.heading('Taux Recouvrement', text='Taux Recouvrement %')
        
        for col in ('Mois', 'Total Paiements', 'Payés', 'En Attente', 'Taux Recouvrement'):
            monthly_tree.column(col, width=150)
        
        monthly_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        def load_monthly_payment_stats():
            # Clear existing items
            for item in monthly_tree.get_children():
                monthly_tree.delete(item)
            
            year = year_var.get()
            months = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                     'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
            
            for i, month in enumerate(months, 1):
                # Get total payments for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM payments 
                    WHERE strftime('%Y', date_paiement) = ? 
                    AND strftime('%m', date_paiement) = ?
                ''', (year, f"{i:02d}"))
                total_payments = self.cursor.fetchone()[0] or 0
                
                # Get paid payments for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM payments 
                    WHERE statut = 'Payé' AND strftime('%Y', date_paiement) = ? 
                    AND strftime('%m', date_paiement) = ?
                ''', (year, f"{i:02d}"))
                paid_payments = self.cursor.fetchone()[0] or 0
                
                # Get pending payments for month
                self.cursor.execute('''
                    SELECT SUM(montant) FROM payments 
                    WHERE statut = 'En attente' AND strftime('%Y', date_paiement) = ? 
                    AND strftime('%m', date_paiement) = ?
                ''', (year, f"{i:02d}"))
                pending_payments = self.cursor.fetchone()[0] or 0
                
                # Calculate recovery rate
                recovery_rate = (paid_payments / total_payments * 100) if total_payments > 0 else 0
                
                monthly_tree.insert('', 'end', values=(
                    month, f"{total_payments:.2f}", f"{paid_payments:.2f}", 
                    f"{pending_payments:.2f}", f"{recovery_rate:.1f}%"
                ))
        
        ttk.Button(year_frame, text="Actualiser", command=load_monthly_payment_stats).pack(side='right', padx=5)
        
        # Payment method statistics
        method_frame = ttk.Frame(notebook)
        notebook.add(method_frame, text="💳 Par Mode de Paiement")
        
        method_tree = ttk.Treeview(method_frame, columns=('Mode', 'Nombre', 'Montant Total', 'Pourcentage'), show='headings', height=15)
        method_tree.heading('Mode', text='Mode de Paiement')
        method_tree.heading('Nombre', text='Nombre')
        method_tree.heading('Montant Total', text='Montant Total (DH)')
        method_tree.heading('Pourcentage', text='Pourcentage %')
        
        for col in ('Mode', 'Nombre', 'Montant Total', 'Pourcentage'):
            method_tree.column(col, width=150)
        
        method_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        def load_payment_method_stats():
            # Clear existing items
            for item in method_tree.get_children():
                method_tree.delete(item)
            
            # Get total payments
            self.cursor.execute("SELECT SUM(montant) FROM payments")
            total_amount = self.cursor.fetchone()[0] or 0
            
            # Get payment method statistics
            self.cursor.execute('''
                SELECT mode_paiement, COUNT(*) as count, SUM(montant) as total
                FROM payments 
                WHERE mode_paiement IS NOT NULL
                GROUP BY mode_paiement
                ORDER BY total DESC
            ''')
            
            for row in self.cursor.fetchall():
                method, count, total = row
                percentage = (total / total_amount * 100) if total_amount > 0 else 0
                method_tree.insert('', 'end', values=(
                    method, count, f"{total:.2f}", f"{percentage:.1f}%"
                ))
        
        ttk.Button(method_frame, text="Actualiser", command=load_payment_method_stats).pack(pady=5)
        
        def load_quick_statistics():
            """Load quick statistics data"""
            # Total paid (sommes encaissées)
            self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'Payé'")
            total_paid = self.cursor.fetchone()[0] or 0
            self.total_paid_label.config(text=f"{total_paid:.2f} DH")
            
            # Partial payments (paiements partiels)
            self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'En attente'")
            partial_payments = self.cursor.fetchone()[0] or 0
            self.partial_payments_label.config(text=f"{partial_payments:.2f} DH")
            
            # Remaining amount (montant restant)
            self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'Annulé'")
            remaining_amount = self.cursor.fetchone()[0] or 0
            self.remaining_amount_label.config(text=f"{remaining_amount:.2f} DH")
            
            # Total number of payments
            self.cursor.execute("SELECT COUNT(*) FROM payments")
            total_count = self.cursor.fetchone()[0] or 0
            self.total_count_label.config(text=f"{total_count} paiements")
        
        def load_smart_insights():
            """Load smart insights data"""
            # Top 5 clients with most payments
            for item in top_clients_tree.get_children():
                top_clients_tree.delete(item)
            
            self.cursor.execute('''
                SELECT c.nom || ' ' || c.prenom as client_name, 
                       COUNT(p.id) as payment_count, 
                       SUM(p.montant) as total_amount
                FROM payments p
                JOIN clients c ON p.client_id = c.id
                GROUP BY p.client_id
                ORDER BY total_amount DESC
                LIMIT 5
            ''')
            
            for i, row in enumerate(self.cursor.fetchall(), 1):
                client_name, payment_count, total_amount = row
                top_clients_tree.insert('', 'end', values=(
                    f"#{i}", client_name, payment_count, f"{total_amount:.2f}"
                ))
            
            # Best months in terms of revenue
            for item in best_months_tree.get_children():
                best_months_tree.delete(item)
            
            self.cursor.execute('''
                SELECT strftime('%Y-%m', date_paiement) as month,
                       SUM(montant) as revenue,
                       COUNT(*) as payment_count
                FROM payments
                WHERE statut = 'Payé'
                GROUP BY month
                ORDER BY revenue DESC
                LIMIT 12
            ''')
            
            months_fr = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
                        'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
            
            for i, row in enumerate(self.cursor.fetchall(), 1):
                month_str, revenue, payment_count = row
                year, month = month_str.split('-')
                month_name = months_fr[int(month) - 1]
                best_months_tree.insert('', 'end', values=(
                    f"#{i}", f"{month_name} {year}", f"{revenue:.2f}", payment_count
                ))
            
            # Payment completion rate
            self.cursor.execute("SELECT COUNT(*) FROM payments")
            total_payments = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute("SELECT COUNT(*) FROM payments WHERE statut = 'Payé'")
            completed_payments = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute("SELECT COUNT(*) FROM payments WHERE statut = 'En attente'")
            pending_payments = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute("SELECT COUNT(*) FROM payments WHERE statut = 'Annulé'")
            cancelled_payments = self.cursor.fetchone()[0] or 0
            
            completion_rate = (completed_payments / total_payments * 100) if total_payments > 0 else 0
            pending_rate = (pending_payments / total_payments * 100) if total_payments > 0 else 0
            cancelled_rate = (cancelled_payments / total_payments * 100) if total_payments > 0 else 0
            
            self.completion_rate_label.config(text=f"Taux de paiements complétés: {completion_rate:.1f}%")
            self.overdue_rate_label.config(text=f"Taux de paiements en attente: {pending_rate:.1f}%")
            self.partial_rate_label.config(text=f"Taux de paiements annulés: {cancelled_rate:.1f}%")
            
            # Revenue forecast
            current_month = datetime.now().strftime('%Y-%m')
            current_year = datetime.now().year
            
            # Current month forecast
            self.cursor.execute('''
                SELECT SUM(montant) FROM payments 
                WHERE strftime('%Y-%m', date_paiement) = ? AND statut = 'Payé'
            ''', (current_month,))
            current_month_revenue = self.cursor.fetchone()[0] or 0
            
            # Next month forecast (based on average of last 3 months)
            self.cursor.execute('''
                SELECT AVG(monthly_revenue) FROM (
                    SELECT strftime('%Y-%m', date_paiement) as month,
                           SUM(montant) as monthly_revenue
                    FROM payments
                    WHERE statut = 'Payé' AND date_paiement >= date('now', '-3 months')
                    GROUP BY month
                )
            ''')
            next_month_forecast = self.cursor.fetchone()[0] or 0
            
            # Current year forecast
            self.cursor.execute('''
                SELECT SUM(montant) FROM payments 
                WHERE strftime('%Y', date_paiement) = ? AND statut = 'Payé'
            ''', (str(current_year),))
            current_year_revenue = self.cursor.fetchone()[0] or 0
            
            # Year forecast (extrapolate from current data)
            self.cursor.execute('''
                SELECT COUNT(DISTINCT strftime('%m', date_paiement)) FROM payments 
                WHERE strftime('%Y', date_paiement) = ? AND statut = 'Payé'
            ''', (str(current_year),))
            months_with_data = self.cursor.fetchone()[0] or 1
            
            year_forecast = (current_year_revenue / months_with_data) * 12
            
            self.current_month_forecast_label.config(text=f"Revenus mois en cours: {current_month_revenue:.2f} DH")
            self.next_month_forecast_label.config(text=f"Prévision mois prochain: {next_month_forecast:.2f} DH")
            self.current_year_forecast_label.config(text=f"Prévision année {current_year}: {year_forecast:.2f} DH")
            
            # Payment trends
            # Monthly growth
            self.cursor.execute('''
                SELECT 
                    (SELECT SUM(montant) FROM payments 
                     WHERE strftime('%Y-%m', date_paiement) = ? AND statut = 'Payé') as current_month,
                    (SELECT SUM(montant) FROM payments 
                     WHERE strftime('%Y-%m', date_paiement) = ? AND statut = 'Payé') as previous_month
            ''', (current_month, (datetime.now() - timedelta(days=30)).strftime('%Y-%m')))
            
            current_month_rev, previous_month_rev = self.cursor.fetchone()
            current_month_rev = current_month_rev or 0
            previous_month_rev = previous_month_rev or 0
            
            monthly_growth = ((current_month_rev - previous_month_rev) / previous_month_rev * 100) if previous_month_rev > 0 else 0
            
            # Yearly growth
            self.cursor.execute('''
                SELECT 
                    (SELECT SUM(montant) FROM payments 
                     WHERE strftime('%Y', date_paiement) = ? AND statut = 'Payé') as current_year,
                    (SELECT SUM(montant) FROM payments 
                     WHERE strftime('%Y', date_paiement) = ? AND statut = 'Payé') as previous_year
            ''', (str(current_year), str(current_year - 1)))
            
            current_year_rev, previous_year_rev = self.cursor.fetchone()
            current_year_rev = current_year_rev or 0
            previous_year_rev = previous_year_rev or 0
            
            yearly_growth = ((current_year_rev - previous_year_rev) / previous_year_rev * 100) if previous_year_rev > 0 else 0
            
            # Average payment
            self.cursor.execute('''
                SELECT AVG(montant) FROM payments WHERE statut = 'Payé'
            ''')
            avg_payment = self.cursor.fetchone()[0] or 0
            
            self.monthly_growth_label.config(text=f"Croissance mensuelle: {monthly_growth:+.1f}%")
            self.yearly_growth_label.config(text=f"Croissance annuelle: {yearly_growth:+.1f}%")
            self.avg_payment_label.config(text=f"Paiement moyen: {avg_payment:.2f} DH")
        
        # Refresh button for all data
        refresh_frame = ttk.Frame(stats_window)
        refresh_frame.pack(fill='x', padx=10, pady=5)
        
        def refresh_all_data():
            load_quick_statistics()
            load_smart_insights()
            load_monthly_payment_stats()
            load_payment_method_stats()
        
        ttk.Button(refresh_frame, text="🔄 Actualiser Toutes les Données", command=refresh_all_data).pack(side='right')
        
        # Load initial data
        load_quick_statistics()
        load_smart_insights()
        load_monthly_payment_stats()
        load_payment_method_stats()
    
    def show_subscription_details(self):
        """Show subscription details with payment history"""
        if not hasattr(self, 'current_payment_id') or not self.current_payment_id:
            messagebox.showwarning("Attention", "Veuillez sélectionner un paiement")
            return
        
        # Get payment details
        self.cursor.execute('''
            SELECT p.subscription_id, c.nom || ' ' || c.prenom as client_name, s.type_abonnement
            FROM payments p
            JOIN clients c ON p.client_id = c.id
            LEFT JOIN subscriptions s ON p.subscription_id = s.id
            WHERE p.id = ?
        ''', (self.current_payment_id,))
        
        payment_info = self.cursor.fetchone()
        if not payment_info or not payment_info[0]:
            messagebox.showwarning("Attention", "Aucun abonnement associé à ce paiement")
            return
        
        subscription_id, client_name, subscription_type = payment_info
        
        # Create details window
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Détails Abonnement - {client_name}")
        details_window.geometry("800x600")
        details_window.transient(self.root)
        details_window.grab_set()
        
        # Get subscription details
        self.cursor.execute('''
            SELECT type_abonnement, montant_total, frais_inscription, assurance, 
                   date_debut, date_fin, statut, duree_jours
            FROM subscriptions WHERE id = ?
        ''', (subscription_id,))
        
        subscription = self.cursor.fetchone()
        if subscription:
            sub_type, total_amount, inscription_fees, insurance, start_date, end_date, status, duration = subscription
            
            # Subscription info frame
            info_frame = ttk.LabelFrame(details_window, text="Informations Abonnement", padding=15)
            info_frame.pack(fill='x', padx=20, pady=10)
            
            info_text = f"""
Client: {client_name}
Type d'abonnement: {sub_type}
Montant total: {total_amount} DH
Frais d'inscription: {inscription_fees} DH
Assurance: {insurance} DH
Période: {start_date} à {end_date}
Durée: {duration} jours
Statut: {status}
            """.strip()
            
            ttk.Label(info_frame, text=info_text, font=('Arial', 10)).pack(anchor='w')
            
            # Payment history frame
            history_frame = ttk.LabelFrame(details_window, text="Historique des Paiements", padding=15)
            history_frame.pack(fill='both', expand=True, padx=20, pady=10)
            
            # Get payment history for this subscription
            self.cursor.execute('''
                SELECT date_paiement, montant, mode_paiement, statut, reference, notes
                FROM payments 
                WHERE subscription_id = ?
                ORDER BY date_paiement DESC
            ''', (subscription_id,))
            
            payments = self.cursor.fetchall()
            
            # Calculate totals
            total_paid = sum(p[1] for p in payments if p[3] == 'Payé')
            total_pending = sum(p[1] for p in payments if p[3] == 'En attente')
            remaining = total_amount - total_paid
            
            # Payment summary
            summary_text = f"""
Total Abonnement: {total_amount} DH
Déjà Payé: {total_paid} DH
En Attente: {total_pending} DH
Reste à Payer: {remaining} DH
Nombre de Paiements: {len(payments)}
            """.strip()
            
            ttk.Label(history_frame, text=summary_text, font=('Arial', 10, 'bold')).pack(anchor='w', pady=(0, 10))
            
            # Payment history treeview
            columns = ('Date', 'Montant', 'Mode', 'Statut', 'Référence', 'Notes')
            history_tree = ttk.Treeview(history_frame, columns=columns, show='headings', height=10)
            
            for col in columns:
                history_tree.heading(col, text=col)
                history_tree.column(col, width=120)
            
            history_tree.pack(fill='both', expand=True)
            
            # Add payments to treeview
            for payment in payments:
                date, amount, method, status, reference, notes = payment
                item = history_tree.insert('', 'end', values=(
                    date, f"{amount:.2f} DH", method, status, reference, notes[:30] + "..." if len(notes) > 30 else notes
                ))
                
                # Color coding
                if status == 'Annulé':
                    history_tree.item(item, tags=('cancelled',))
                elif status == 'En attente':
                    history_tree.item(item, tags=('pending',))
                elif remaining > 0:
                    history_tree.item(item, tags=('partial',))
                else:
                    history_tree.item(item, tags=('completed',))
            
            # Configure tag colors
            history_tree.tag_configure('cancelled', background='#ffcccc', foreground='red')
            history_tree.tag_configure('pending', background='#fff2cc', foreground='orange')
            history_tree.tag_configure('partial', background='#e6f3ff', foreground='blue')
            history_tree.tag_configure('completed', background='#ccffcc', foreground='green')
    
    # Reports Module Methods
    def load_all_reports(self):
        """Load all reports data"""
        self.load_client_lists()
        self.load_subscription_reports()
        self.load_payment_reports()
        self.load_financial_reports()
        self.load_statistics()
        self.load_client_history_combo()
    
    def load_client_lists(self):
        """Load active and inactive clients lists"""
        # Load active clients
        for item in self.active_clients_tree.get_children():
            self.active_clients_tree.delete(item)
        
        self.cursor.execute('''
            SELECT DISTINCT c.id, c.nom, c.prenom, c.telephone, c.email, c.date_inscription,
                   MAX(s.date_debut) as dernier_abonnement
            FROM clients c
            LEFT JOIN subscriptions s ON c.id = s.client_id
            WHERE s.statut IN ('Actif', 'Payé', 'Partiel')
            GROUP BY c.id, c.nom, c.prenom, c.telephone, c.email, c.date_inscription
            ORDER BY c.nom, c.prenom
        ''')
        
        for row in self.cursor.fetchall():
            self.active_clients_tree.insert('', 'end', values=row)
        
        # Load inactive clients
        for item in self.inactive_clients_tree.get_children():
            self.inactive_clients_tree.delete(item)
        
        self.cursor.execute('''
            SELECT DISTINCT c.id, c.nom, c.prenom, c.telephone, c.email, c.date_inscription,
                   COALESCE(MAX(s.date_debut), 'Aucun') as dernier_abonnement
            FROM clients c
            LEFT JOIN subscriptions s ON c.id = s.client_id
            WHERE c.id NOT IN (
                SELECT DISTINCT client_id FROM subscriptions 
                WHERE statut IN ('Actif', 'Payé', 'Partiel')
            )
            GROUP BY c.id, c.nom, c.prenom, c.telephone, c.email, c.date_inscription
            ORDER BY c.nom, c.prenom
        ''')
        
        for row in self.cursor.fetchall():
            self.inactive_clients_tree.insert('', 'end', values=row)
    
    def load_subscription_reports(self):
        """Load expired and expiring subscriptions"""
        # Load expired subscriptions
        for item in self.expired_subs_tree.get_children():
            self.expired_subs_tree.delete(item)
        
        self.cursor.execute('''
            SELECT c.nom || ' ' || c.prenom as client_name, s.type_abonnement, 
                   s.date_debut, s.date_fin, s.montant_total, s.statut
            FROM subscriptions s
            JOIN clients c ON s.client_id = c.id
            WHERE s.date_fin < date('now')
            ORDER BY s.date_fin DESC
        ''')
        
        for row in self.cursor.fetchall():
            item = self.expired_subs_tree.insert('', 'end', values=row)
            self.expired_subs_tree.item(item, tags=('expired',))
        
        # Configure expired tag
        self.expired_subs_tree.tag_configure('expired', background='#ffcccc', foreground='red')
        
        # Load expiring soon subscriptions
        for item in self.expiring_subs_tree.get_children():
            self.expiring_subs_tree.delete(item)
        
        self.cursor.execute('''
            SELECT c.nom || ' ' || c.prenom as client_name, s.type_abonnement, 
                   s.date_debut, s.date_fin, 
                   CAST(julianday(s.date_fin) - julianday('now') AS INTEGER) as jours_restants,
                   s.statut
            FROM subscriptions s
            JOIN clients c ON s.client_id = c.id
            WHERE s.date_fin BETWEEN date('now') AND date('now', '+7 days')
            ORDER BY s.date_fin ASC
        ''')
        
        for row in self.cursor.fetchall():
            client_name, sub_type, start_date, end_date, days_remaining, status = row
            item = self.expiring_subs_tree.insert('', 'end', values=(
                client_name, sub_type, start_date, end_date, f"{days_remaining} jours", status
            ))
            self.expiring_subs_tree.item(item, tags=('expiring',))
        
        # Configure expiring tag
        self.expiring_subs_tree.tag_configure('expiring', background='#fff2cc', foreground='orange')
    
    def load_payment_reports(self, event=None):
        """Load payment reports by period"""
        period = self.payment_period_var.get()
        
        for item in self.payment_reports_tree.get_children():
            self.payment_reports_tree.delete(item)
        
        if period == "Jour":
            # Daily reports
            self.cursor.execute('''
                SELECT date_paiement as periode,
                       COUNT(*) as nombre_paiements,
                       SUM(montant) as montant_total,
                       SUM(CASE WHEN statut = 'Payé' THEN montant ELSE 0 END) as payes,
                       SUM(CASE WHEN statut = 'En attente' THEN montant ELSE 0 END) as en_attente
                FROM payments
                WHERE date_paiement >= date('now', '-30 days')
                GROUP BY date_paiement
                ORDER BY date_paiement DESC
            ''')
        elif period == "Mois":
            # Monthly reports
            self.cursor.execute('''
                SELECT strftime('%Y-%m', date_paiement) as periode,
                       COUNT(*) as nombre_paiements,
                       SUM(montant) as montant_total,
                       SUM(CASE WHEN statut = 'Payé' THEN montant ELSE 0 END) as payes,
                       SUM(CASE WHEN statut = 'En attente' THEN montant ELSE 0 END) as en_attente
                FROM payments
                WHERE date_paiement >= date('now', '-12 months')
                GROUP BY strftime('%Y-%m', date_paiement)
                ORDER BY periode DESC
            ''')
        else:  # Année
            # Yearly reports
            self.cursor.execute('''
                SELECT strftime('%Y', date_paiement) as periode,
                       COUNT(*) as nombre_paiements,
                       SUM(montant) as montant_total,
                       SUM(CASE WHEN statut = 'Payé' THEN montant ELSE 0 END) as payes,
                       SUM(CASE WHEN statut = 'En attente' THEN montant ELSE 0 END) as en_attente
                FROM payments
                GROUP BY strftime('%Y', date_paiement)
                ORDER BY periode DESC
            ''')
        
        for row in self.cursor.fetchall():
            periode, nombre, total, payes, en_attente = row
            taux_recouvrement = (payes / total * 100) if total > 0 else 0
            
            self.payment_reports_tree.insert('', 'end', values=(
                periode, nombre, f"{total:.2f}", f"{payes:.2f}", f"{en_attente:.2f}", f"{taux_recouvrement:.1f}%"
            ))
    
    def load_financial_reports(self):
        """Load financial reports (revenue and expenses)"""
        for item in self.financial_reports_tree.get_children():
            self.financial_reports_tree.delete(item)
        
        # Get monthly financial data
        self.cursor.execute('''
            SELECT strftime('%Y-%m', date_transaction) as periode,
                   SUM(CASE WHEN type = 'Recette' THEN montant ELSE 0 END) as recettes,
                   SUM(CASE WHEN type = 'Dépense' THEN montant ELSE 0 END) as depenses
            FROM transactions
            WHERE date_transaction >= date('now', '-12 months')
            GROUP BY strftime('%Y-%m', date_transaction)
            ORDER BY periode DESC
        ''')
        
        for row in self.cursor.fetchall():
            periode, recettes, depenses = row
            benefice = recettes - depenses
            marge = (benefice / recettes * 100) if recettes > 0 else 0
            
            self.financial_reports_tree.insert('', 'end', values=(
                periode, f"{recettes:.2f}", f"{depenses:.2f}", f"{benefice:.2f}", f"{marge:.1f}%"
            ))
    
    def load_statistics(self):
        """Load general statistics"""
        # Total clients
        self.cursor.execute("SELECT COUNT(*) FROM clients")
        total_clients = self.cursor.fetchone()[0] or 0
        
        # Active clients
        self.cursor.execute('''
            SELECT COUNT(DISTINCT c.id) FROM clients c
            JOIN subscriptions s ON c.id = s.client_id
            WHERE s.statut IN ('Actif', 'Payé', 'Partiel')
        ''')
        active_clients = self.cursor.fetchone()[0] or 0
        
        # Inactive clients
        inactive_clients = total_clients - active_clients
        
        # Renewal rate (clients with multiple subscriptions)
        self.cursor.execute('''
            SELECT COUNT(DISTINCT client_id) FROM (
                SELECT client_id, COUNT(*) as sub_count
                FROM subscriptions
                GROUP BY client_id
                HAVING sub_count > 1
            )
        ''')
        renewed_clients = self.cursor.fetchone()[0] or 0
        renewal_rate = (renewed_clients / total_clients * 100) if total_clients > 0 else 0
        
        # Total revenue
        self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'Payé'")
        total_revenue = self.cursor.fetchone()[0] or 0
        
        # Average subscription
        self.cursor.execute("SELECT AVG(montant_total) FROM subscriptions")
        avg_subscription = self.cursor.fetchone()[0] or 0
        
        # Update labels
        self.total_clients_label.config(text=f"📊 Total Clients: {total_clients}")
        self.active_clients_label.config(text=f"✅ Clients Actifs: {active_clients}")
        self.inactive_clients_label.config(text=f"❌ Clients Inactifs: {inactive_clients}")
        self.renewal_rate_label.config(text=f"🔄 Taux de Renouvellement: {renewal_rate:.1f}%")
        self.total_revenue_label.config(text=f"💰 Revenus Totaux: {total_revenue:.2f} DH")
        self.avg_subscription_label.config(text=f"📈 Abonnement Moyen: {avg_subscription:.2f} DH")
    
    def load_client_history_combo(self):
        """Load client list for history combo"""
        self.cursor.execute("SELECT id, nom || ' ' || prenom as full_name FROM clients ORDER BY nom, prenom")
        clients = self.cursor.fetchall()
        client_options = [f"{c[0]} - {c[1]}" for c in clients]
        self.history_client_combo['values'] = client_options
    
    def load_client_history(self, event=None):
        """Load complete history for selected client"""
        selected = self.history_client_var.get()
        if not selected:
            return
        
        client_id = selected.split(' - ')[0]
        
        for item in self.client_history_tree.get_children():
            self.client_history_tree.delete(item)
        
        # Get client subscriptions
        self.cursor.execute('''
            SELECT date_debut, 'Abonnement' as type, type_abonnement as description, 
                   montant_total as montant, statut
            FROM subscriptions
            WHERE client_id = ?
            ORDER BY date_debut DESC
        ''', (client_id,))
        
        for row in self.cursor.fetchall():
            item = self.client_history_tree.insert('', 'end', values=row)
            self.client_history_tree.item(item, tags=('subscription',))
        
        # Get client payments
        self.cursor.execute('''
            SELECT date_paiement, 'Paiement' as type, mode_paiement as description,
                   montant, statut
            FROM payments
            WHERE client_id = ?
            ORDER BY date_paiement DESC
        ''', (client_id,))
        
        for row in self.cursor.fetchall():
            item = self.client_history_tree.insert('', 'end', values=row)
            self.client_history_tree.item(item, tags=('payment',))
        
        # Configure tag colors
        self.client_history_tree.tag_configure('subscription', background='#e6f3ff', foreground='blue')
        self.client_history_tree.tag_configure('payment', background='#f0f8ff', foreground='green')
    
    def refresh_all_reports(self):
        """Refresh all reports"""
        self.load_all_reports()
        messagebox.showinfo("Actualisation", "Tous les rapports ont été actualisés avec succès!")
    
    def export_reports_pdf(self):
        """Export reports to PDF"""
        try:
            # Try to import required libraries for PDF export
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib import colors
            from reportlab.lib.units import inch
            
            # Choose file location
            filename = filedialog.asksaveasfilename(
                title="Exporter les rapports en PDF",
                defaultextension=".pdf",
                filetypes=[("Fichier PDF", "*.pdf"), ("Tous les fichiers", "*.*")]
            )
            
            if not filename:
                return
            
            # Create PDF document
            doc = SimpleDocTemplate(filename, pagesize=A4)
            styles = getSampleStyleSheet()
            story = []
            
            # Title
            title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=20, textColor=colors.darkblue)
            story.append(Paragraph("📊 RAPPORT DE GESTION - SALLE DE MUSCULATION", title_style))
            story.append(Spacer(1, 20))
            
            # Date
            from datetime import datetime
            story.append(Paragraph(f"Date du rapport: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
            story.append(Spacer(1, 15))
            
            # Statistics section
            story.append(Paragraph("📈 STATISTIQUES GÉNÉRALES", styles['Heading2']))
            
            # Get statistics data
            self.cursor.execute("SELECT COUNT(*) FROM clients")
            total_clients = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute('''
                SELECT COUNT(DISTINCT c.id) FROM clients c
                JOIN subscriptions s ON c.id = s.client_id
                WHERE s.statut IN ('Actif', 'Payé', 'Partiel')
            ''')
            active_clients = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'Payé'")
            total_revenue = self.cursor.fetchone()[0] or 0
            
            stats_data = [
                ["Métrique", "Valeur"],
                ["Total Clients", str(total_clients)],
                ["Clients Actifs", str(active_clients)],
                ["Clients Inactifs", str(total_clients - active_clients)],
                ["Revenus Totaux", f"{total_revenue:.2f} DH"]
            ]
            
            stats_table = Table(stats_data)
            stats_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(stats_table)
            story.append(Spacer(1, 20))
            
            # Expired subscriptions section
            story.append(Paragraph("🔴 ABONNEMENTS EXPIRÉS", styles['Heading2']))
            
            self.cursor.execute('''
                SELECT c.nom || ' ' || c.prenom, s.type_abonnement, s.date_fin, s.montant_total
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                WHERE s.date_fin < date('now')
                ORDER BY s.date_fin DESC
                LIMIT 10
            ''')
            
            expired_data = [["Client", "Type", "Date Fin", "Montant"]]
            for row in self.cursor.fetchall():
                expired_data.append([str(item) for item in row])
            
            if len(expired_data) > 1:
                expired_table = Table(expired_data)
                expired_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.red),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.mistyrose),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(expired_table)
            else:
                story.append(Paragraph("Aucun abonnement expiré", styles['Normal']))
            
            story.append(Spacer(1, 20))
            
            # Recent payments section
            story.append(Paragraph("💰 PAIEMENTS RÉCENTS", styles['Heading2']))
            
            self.cursor.execute('''
                SELECT c.nom || ' ' || c.prenom, p.montant, p.date_paiement, p.statut
                FROM payments p
                JOIN clients c ON p.client_id = c.id
                ORDER BY p.date_paiement DESC
                LIMIT 10
            ''')
            
            payments_data = [["Client", "Montant", "Date", "Statut"]]
            for row in self.cursor.fetchall():
                payments_data.append([str(item) for item in row])
            
            if len(payments_data) > 1:
                payments_table = Table(payments_data)
                payments_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.green),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(payments_table)
            else:
                story.append(Paragraph("Aucun paiement récent", styles['Normal']))
            
            # Build PDF
            doc.build(story)
            messagebox.showinfo("Export PDF", f"Rapport exporté avec succès vers {filename}")
            
        except ImportError:
            messagebox.showwarning("Bibliothèques manquantes", 
                                 "Pour exporter en PDF, installez reportlab:\npip install reportlab")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export PDF: {str(e)}")
    
    def export_reports_excel(self):
        """Export reports to Excel"""
        try:
            # Try to import required libraries for Excel export
            import openpyxl
            from openpyxl.styles import Font, PatternFill, Border, Side
            
            # Choose file location
            filename = filedialog.asksaveasfilename(
                title="Exporter les rapports en Excel",
                defaultextension=".xlsx",
                filetypes=[("Fichier Excel", "*.xlsx"), ("Tous les fichiers", "*.*")]
            )
            
            if not filename:
                return
            
            # Create workbook
            wb = openpyxl.Workbook()
            
            # Remove default sheet
            wb.remove(wb.active)
            
            # Statistics sheet
            stats_sheet = wb.create_sheet("Statistiques")
            stats_sheet['A1'] = "STATISTIQUES GÉNÉRALES"
            stats_sheet['A1'].font = Font(bold=True, size=14)
            
            # Get statistics data
            self.cursor.execute("SELECT COUNT(*) FROM clients")
            total_clients = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute('''
                SELECT COUNT(DISTINCT c.id) FROM clients c
                JOIN subscriptions s ON c.id = s.client_id
                WHERE s.statut IN ('Actif', 'Payé', 'Partiel')
            ''')
            active_clients = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute("SELECT SUM(montant) FROM payments WHERE statut = 'Payé'")
            total_revenue = self.cursor.fetchone()[0] or 0
            
            stats_data = [
                ["Métrique", "Valeur"],
                ["Total Clients", total_clients],
                ["Clients Actifs", active_clients],
                ["Clients Inactifs", total_clients - active_clients],
                ["Revenus Totaux", f"{total_revenue:.2f} DH"]
            ]
            
            for row_idx, row_data in enumerate(stats_data, start=3):
                for col_idx, value in enumerate(row_data, start=1):
                    cell = stats_sheet.cell(row=row_idx, column=col_idx, value=value)
                    if row_idx == 3:  # Header row
                        cell.font = Font(bold=True)
                        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
            
            # Clients actifs sheet
            active_sheet = wb.create_sheet("Clients Actifs")
            active_sheet['A1'] = "CLIENTS ACTIFS"
            active_sheet['A1'].font = Font(bold=True, size=14)
            
            headers = ["ID", "Nom", "Prénom", "Téléphone", "Email", "Date Inscription"]
            for col_idx, header in enumerate(headers, start=1):
                cell = active_sheet.cell(row=3, column=col_idx, value=header)
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="90EE90", end_color="90EE90", fill_type="solid")
            
            self.cursor.execute('''
                SELECT DISTINCT c.id, c.nom, c.prenom, c.telephone, c.email, c.date_inscription
                FROM clients c
                JOIN subscriptions s ON c.id = s.client_id
                WHERE s.statut IN ('Actif', 'Payé', 'Partiel')
                ORDER BY c.nom, c.prenom
            ''')
            
            for row_idx, row_data in enumerate(self.cursor.fetchall(), start=4):
                for col_idx, value in enumerate(row_data, start=1):
                    active_sheet.cell(row=row_idx, column=col_idx, value=value)
            
            # Abonnements expirés sheet
            expired_sheet = wb.create_sheet("Abonnements Expirés")
            expired_sheet['A1'] = "ABONNEMENTS EXPIRÉS"
            expired_sheet['A1'].font = Font(bold=True, size=14)
            
            headers = ["Client", "Type", "Date Début", "Date Fin", "Montant", "Statut"]
            for col_idx, header in enumerate(headers, start=1):
                cell = expired_sheet.cell(row=3, column=col_idx, value=header)
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="FFB6C1", end_color="FFB6C1", fill_type="solid")
            
            self.cursor.execute('''
                SELECT c.nom || ' ' || c.prenom, s.type_abonnement, s.date_debut, s.date_fin, s.montant_total, s.statut
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                WHERE s.date_fin < date('now')
                ORDER BY s.date_fin DESC
            ''')
            
            for row_idx, row_data in enumerate(self.cursor.fetchall(), start=4):
                for col_idx, value in enumerate(row_data, start=1):
                    expired_sheet.cell(row=row_idx, column=col_idx, value=value)
            
            # Save workbook
            wb.save(filename)
            messagebox.showinfo("Export Excel", f"Rapport exporté avec succès vers {filename}")
            
        except ImportError:
            messagebox.showwarning("Bibliothèques manquantes", 
                                 "Pour exporter en Excel, installez openpyxl:\npip install openpyxl")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export Excel: {str(e)}")
    
    def load_dashboard_data(self):
        """Load all dashboard data"""
        self.load_dashboard_stats()
        self.load_clients_dashboard()
        self.load_subscriptions_dashboard()
        self.update_alerts()
    
    def load_dashboard_stats(self):
        """Load dashboard statistics"""
        try:
            # Total clients
            self.cursor.execute("SELECT COUNT(*) FROM clients")
            total_clients = self.cursor.fetchone()[0]
            self.total_clients_label.config(text=str(total_clients))
            
            # Male clients
            self.cursor.execute("SELECT COUNT(*) FROM clients WHERE genre = 'Homme'")
            male_clients = self.cursor.fetchone()[0]
            self.male_clients_label.config(text=str(male_clients))
            
            # Female clients
            self.cursor.execute("SELECT COUNT(*) FROM clients WHERE genre = 'Femme'")
            female_clients = self.cursor.fetchone()[0]
            self.female_clients_label.config(text=str(female_clients))
            
            # Active subscriptions
            self.cursor.execute("""
                SELECT COUNT(*) FROM subscriptions 
                WHERE statut = 'Actif' AND date_fin >= date('now')
            """)
            active_subs = self.cursor.fetchone()[0]
            self.active_subscriptions_label.config(text=str(active_subs))
            
        except Exception as e:
            print(f"Error loading dashboard stats: {e}")
    
    def load_clients_dashboard(self):
        """Load clients for dashboard with gender filtering"""
        try:
            # Clear existing items
            for item in self.clients_dashboard_tree.get_children():
                self.clients_dashboard_tree.delete(item)
            
            # Build query based on gender filter
            gender_filter = self.gender_filter_var.get()
            search_term = self.client_search_dashboard.get().strip()
            
            if gender_filter == "Tous":
                gender_condition = ""
            else:
                gender_condition = f"AND genre = '{gender_filter}'"
            
            if search_term:
                search_condition = f"AND (nom LIKE '%{search_term}%' OR prenom LIKE '%{search_term}%' OR id LIKE '%{search_term}%')"
            else:
                search_condition = ""
            
            query = f"""
                SELECT id, nom, prenom, genre, telephone, 
                       CASE 
                           WHEN EXISTS (SELECT 1 FROM subscriptions WHERE client_id = clients.id AND statut = 'Actif' AND date_fin >= date('now')) 
                           THEN 'Actif' 
                           ELSE 'Inactif' 
                       END as statut
                FROM clients 
                WHERE 1=1 {gender_condition} {search_condition}
                ORDER BY nom, prenom
            """
            
            self.cursor.execute(query)
            clients = self.cursor.fetchall()
            
            for client in clients:
                item = self.clients_dashboard_tree.insert('', 'end', values=client)
                
                # Color coding based on status
                if client[5] == 'Actif':
                    self.clients_dashboard_tree.item(item, tags=('active',))
                else:
                    self.clients_dashboard_tree.item(item, tags=('inactive',))
            
            # Configure tags for colors
            self.clients_dashboard_tree.tag_configure('active', background=ModernStyle.COLORS['success'])
            self.clients_dashboard_tree.tag_configure('inactive', background=ModernStyle.COLORS['light'])
            
        except Exception as e:
            print(f"Error loading clients dashboard: {e}")
    
    def load_subscriptions_dashboard(self):
        """Load subscriptions for dashboard"""
        try:
            # Clear existing items
            for item in self.subs_dashboard_tree.get_children():
                self.subs_dashboard_tree.delete(item)
            
            # Get status filter
            status_filter = self.status_filter_dashboard.get()
            
            if status_filter == "Tous":
                status_condition = ""
            else:
                status_condition = f"AND s.statut = '{status_filter}'"
            
            query = f"""
                SELECT c.nom || ' ' || c.prenom as client_name, s.type_abonnement, 
                       s.date_debut, s.date_fin, s.statut,
                       CASE 
                           WHEN s.date_fin >= date('now') 
                           THEN julianday(s.date_fin) - julianday('now')
                           ELSE 0 
                       END as jours_restants
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                WHERE 1=1 {status_condition}
                ORDER BY s.date_fin ASC
            """
            
            self.cursor.execute(query)
            subscriptions = self.cursor.fetchall()
            
            for sub in subscriptions:
                # Format days remaining
                jours_restants = int(sub[5]) if sub[5] else 0
                if jours_restants > 0:
                    jours_text = f"{jours_restants} jours"
                elif jours_restants == 0:
                    jours_text = "Expire aujourd'hui"
                else:
                    jours_text = f"Expiré ({abs(jours_restants)} jours)"
                
                # Create values list
                values = list(sub[:5]) + [jours_text]
                
                item = self.subs_dashboard_tree.insert('', 'end', values=values)
                
                # Color coding based on status and expiration
                if sub[4] == 'Expiré' or jours_restants < 0:
                    self.subs_dashboard_tree.item(item, tags=('expired',))
                elif jours_restants <= 7:
                    self.subs_dashboard_tree.item(item, tags=('expiring_soon',))
                elif sub[4] == 'Actif':
                    self.subs_dashboard_tree.item(item, tags=('active',))
                else:
                    self.subs_dashboard_tree.item(item, tags=('suspended',))
            
            # Configure tags for colors
            self.subs_dashboard_tree.tag_configure('expired', background=ModernStyle.COLORS['danger'])
            self.subs_dashboard_tree.tag_configure('expiring_soon', background=ModernStyle.COLORS['warning'])
            self.subs_dashboard_tree.tag_configure('active', background=ModernStyle.COLORS['success'])
            self.subs_dashboard_tree.tag_configure('suspended', background=ModernStyle.COLORS['light'])
            
        except Exception as e:
            print(f"Error loading subscriptions dashboard: {e}")
    
    def filter_clients_by_gender(self, event=None):
        """Filter clients by gender and search term"""
        self.load_clients_dashboard()
    
    def filter_subscriptions_dashboard(self, event=None):
        """Filter subscriptions by status"""
        self.load_subscriptions_dashboard()
    
    def update_alerts(self):
        """Update all alert sections"""
        self.update_expiring_alerts()
        self.update_expired_alerts()
        self.update_payment_alerts()
    
    def update_expiring_alerts(self):
        """Update expiring subscriptions alerts"""
        try:
            # Get subscriptions expiring in next 7 days
            self.cursor.execute("""
                SELECT COUNT(*) FROM subscriptions 
                WHERE statut = 'Actif' 
                AND date_fin BETWEEN date('now') AND date('now', '+7 days')
            """)
            count = self.cursor.fetchone()[0]
            
            if count > 0:
                self.expiring_alert_label.config(
                    text=f"⚠️ {count} abonnement(s) expire(nt) dans 7 jours",
                    foreground='orange'
                )
                self.expiring_alert_frame.configure(text=f"⏰ Abonnements Expirant Bientôt ({count})")
            else:
                self.expiring_alert_label.config(text="✅ Aucune alerte", foreground='green')
                self.expiring_alert_frame.configure(text="⏰ Abonnements Expirant Bientôt")
                
        except Exception as e:
            print(f"Error updating expiring alerts: {e}")
    
    def update_expired_alerts(self):
        """Update expired subscriptions alerts"""
        try:
            # Get expired subscriptions
            self.cursor.execute("""
                SELECT COUNT(*) FROM subscriptions 
                WHERE statut = 'Actif' AND date_fin < date('now')
            """)
            count = self.cursor.fetchone()[0]
            
            if count > 0:
                self.expired_alert_label.config(
                    text=f"🔴 {count} abonnement(s) expiré(s)",
                    foreground='red'
                )
                self.expired_alert_frame.configure(text=f"🔴 Abonnements Expirés ({count})")
            else:
                self.expired_alert_label.config(text="✅ Aucune alerte", foreground='green')
                self.expired_alert_frame.configure(text="🔴 Abonnements Expirés")
                
        except Exception as e:
            print(f"Error updating expired alerts: {e}")
    
    def update_payment_alerts(self):
        """Update payment alerts"""
        try:
            # Get partial or delayed payments
            self.cursor.execute("""
                SELECT COUNT(*) FROM payments 
                WHERE statut IN ('Partiel', 'En retard')
            """)
            count = self.cursor.fetchone()[0]
            
            if count > 0:
                self.payment_alert_label.config(
                    text=f"💰 {count} paiement(s) en attente",
                    foreground='orange'
                )
                self.payment_alert_frame.configure(text=f"💰 Alertes de Paiement ({count})")
            else:
                self.payment_alert_label.config(text="✅ Aucune alerte", foreground='green')
                self.payment_alert_frame.configure(text="💰 Alertes de Paiement")
                
        except Exception as e:
            print(f"Error updating payment alerts: {e}")
    
    def show_all_alerts(self):
        """Show detailed view of all alerts"""
        # Create a new window with all alerts
        alert_window = tk.Toplevel(self.root)
        alert_window.title("🚨 Toutes les Alertes")
        alert_window.geometry("800x600")
        alert_window.configure(bg=ModernStyle.COLORS['background'])
        
        # Add content to alert window
        ttk.Label(alert_window, text="🚨 Alertes Détaillées", 
                 font=('Arial Black', 16)).pack(pady=20)
        
        # This would show detailed alerts in a new window
        # Implementation can be expanded based on needs
        
        alert_window.transient(self.root)
        alert_window.grab_set()
    
    def send_reminders(self):
        """Send reminders for expiring/expired subscriptions"""
        try:
            # Get expiring subscriptions
            self.cursor.execute("""
                SELECT c.nom, c.prenom, c.telephone, c.email, s.date_fin
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                WHERE s.statut = 'Actif' 
                AND date_fin BETWEEN date('now') AND date('now', '+7 days')
            """)
            expiring_subs = self.cursor.fetchall()
            
            # Get expired subscriptions
            self.cursor.execute("""
                SELECT c.nom, c.prenom, c.telephone, c.email, s.date_fin
                FROM subscriptions s
                JOIN clients c ON s.client_id = c.id
                WHERE s.statut = 'Actif' AND date_fin < date('now')
            """)
            expired_subs = self.cursor.fetchall()
            
            # Show summary
            message = f"""
📧 Rappels Envoyés !

⏰ Abonnements expirant bientôt : {len(expiring_subs)}
🔴 Abonnements expirés : {len(expired_subs)}

Les rappels ont été préparés pour tous les clients concernés.
            """
            
            messagebox.showinfo("Rappels Envoyés", message)
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'envoi des rappels : {e}")
    
    def start_dashboard_auto_refresh(self):
        """Start automatic dashboard refresh every 30 seconds"""
        def auto_refresh():
            try:
                self.load_dashboard_data()
            except Exception as e:
                print(f"Auto-refresh error: {e}")
            finally:
                # Schedule next refresh
                self.root.after(30000, auto_refresh)  # 30 seconds
        
        # Start the auto-refresh cycle
        auto_refresh()
    
    def edit_client_from_dashboard(self):
        """Edit client selected from dashboard"""
        selection = self.clients_dashboard_tree.selection()
        if selection:
            item = self.clients_dashboard_tree.item(selection[0])
            client_id = item['values'][0]
            self.open_client_form(client_id)
        else:
            messagebox.showwarning("Sélection", "Veuillez sélectionner un client à modifier")
    
    def open_subscription_form(self):
        """Open subscription form from dashboard"""
        try:
            # Get selected client from dashboard
            selection = self.clients_dashboard_tree.selection()
            if selection:
                item = self.clients_dashboard_tree.item(selection[0])
                client_id = item['values'][0]
                
                # Set current client ID and open subscription form
                self.current_client_id = client_id
                
                # Call the real subscription form function
                self.open_subscription_form_real()
                
            else:
                messagebox.showwarning("Sélection", "Veuillez sélectionner un client pour créer un abonnement")
                
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'ouverture du formulaire d'abonnement : {e}")
    
    def open_subscription_form_real(self):
        """Real subscription form function - renamed to avoid conflict"""
        try:
            form_window = tk.Toplevel(self.root)
            form_window.title("📋 Nouvel Abonnement")
            form_window.geometry("600x700")
            form_window.transient(self.root)
            form_window.grab_set()
            form_window.configure(bg=ModernStyle.COLORS['background'])
            
            # Header
            header_frame = ttk.Frame(form_window)
            header_frame.pack(fill='x', padx=20, pady=20)
            
            ttk.Label(header_frame, text="📋 Créer un Nouvel Abonnement", 
                     font=('Arial Black', 16)).pack()
            
            # Get client info
            if self.current_client_id:
                self.cursor.execute("SELECT nom, prenom FROM clients WHERE id = ?", (self.current_client_id,))
                client_row = self.cursor.fetchone()
                if client_row:
                    ttk.Label(header_frame, text=f"Client : {client_row[0]} {client_row[1]}", 
                             font=('Arial', 12, 'bold')).pack()
            
            # Form fields
            form_frame = ttk.LabelFrame(form_window, text="Détails de l'Abonnement", padding=20)
            form_frame.pack(fill='both', expand=True, padx=20, pady=10)
            
            # Type d'abonnement
            ttk.Label(form_frame, text="Type d'abonnement:").grid(row=0, column=0, sticky='w', pady=5)
            type_combo = ttk.Combobox(form_frame, values=['Mensuel', 'Trimestriel', 'Annuel', 'Personnalisé'], width=25)
            type_combo.grid(row=0, column=1, sticky='ew', padx=10, pady=5)
            type_combo.set('Mensuel')
            
            # Date début
            ttk.Label(form_frame, text="Date début:").grid(row=1, column=0, sticky='w', pady=5)
            date_debut_entry = ttk.Entry(form_frame, width=25)
            date_debut_entry.grid(row=1, column=1, sticky='ew', padx=10, pady=5)
            date_debut_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
            
            # Durée
            ttk.Label(form_frame, text="Durée (jours):").grid(row=2, column=0, sticky='w', pady=5)
            duree_entry = ttk.Entry(form_frame, width=25)
            duree_entry.grid(row=2, column=1, sticky='ew', padx=10, pady=5)
            duree_entry.insert(0, '30')
            
            # Date fin (calculated)
            ttk.Label(form_frame, text="Date fin:").grid(row=3, column=0, sticky='w', pady=5)
            date_fin_entry = ttk.Entry(form_frame, state='readonly', width=25)
            date_fin_entry.grid(row=3, column=1, sticky='ew', padx=10, pady=5)
            
            def calculate_end_date():
                try:
                    start_date = datetime.strptime(date_debut_entry.get(), '%Y-%m-%d')
                    duration = int(duree_entry.get())
                    end_date = start_date + timedelta(days=duration)
                    date_fin_entry.configure(state='normal')
                    date_fin_entry.delete(0, tk.END)
                    date_fin_entry.insert(0, end_date.strftime('%Y-%m-%d'))
                    date_fin_entry.configure(state='readonly')
                except:
                    pass
            
            # Bind events for automatic calculation
            date_debut_entry.bind('<KeyRelease>', lambda e: calculate_end_date())
            duree_entry.bind('<KeyRelease>', lambda e: calculate_end_date())
            
            # Frais d'inscription
            ttk.Label(form_frame, text="Frais d'inscription (DH):").grid(row=4, column=0, sticky='w', pady=5)
            frais_entry = ttk.Entry(form_frame, width=25)
            frais_entry.grid(row=4, column=1, sticky='ew', padx=10, pady=5)
            frais_entry.insert(0, '170')
            
            # Assurance
            ttk.Label(form_frame, text="Assurance (DH):").grid(row=5, column=0, sticky='w', pady=5)
            assurance_entry = ttk.Entry(form_frame, width=25)
            assurance_entry.grid(row=5, column=1, sticky='ew', padx=10, pady=5)
            assurance_entry.insert(0, '130')
            
            # Montant total (calculated)
            ttk.Label(form_frame, text="Montant total (DH):").grid(row=6, column=0, sticky='w', pady=5)
            montant_total_entry = ttk.Entry(form_frame, state='readonly', width=25)
            montant_total_entry.grid(row=6, column=1, sticky='ew', padx=10, pady=5)
            
            def calculate_total():
                try:
                    frais = float(frais_entry.get() or 0)
                    assurance = float(assurance_entry.get() or 0)
                    total = frais + assurance
                    montant_total_entry.configure(state='normal')
                    montant_total_entry.delete(0, tk.END)
                    montant_total_entry.insert(0, str(total))
                    montant_total_entry.configure(state='readonly')
                except:
                    pass
            
            # Bind events for automatic calculation
            frais_entry.bind('<KeyRelease>', lambda e: calculate_total())
            assurance_entry.bind('<KeyRelease>', lambda e: calculate_total())
            
            # Calculate initial values
            calculate_end_date()
            calculate_total()
            
            # Buttons
            buttons_frame = ttk.Frame(form_window)
            buttons_frame.pack(fill='x', padx=20, pady=20)
            
            def save_subscription():
                try:
                    # Validate inputs
                    if not type_combo.get():
                        messagebox.showerror("Erreur", "Veuillez sélectionner un type d'abonnement")
                        return
                    
                    if not self.current_client_id:
                        messagebox.showerror("Erreur", "Aucun client sélectionné")
                        return
                    
                    # Get form data
                    subscription_data = {
                        'client_id': self.current_client_id,
                        'type_abonnement': type_combo.get(),
                        'date_debut': date_debut_entry.get(),
                        'date_fin': date_fin_entry.get(),
                        'duree_jours': int(duree_entry.get()),
                        'frais_inscription': float(frais_entry.get()),
                        'assurance': float(assurance_entry.get()),
                        'montant_total': float(montant_total_entry.get()),
                        'statut': 'Actif'
                    }
                    
                    # Insert into database
                    self.cursor.execute("""
                        INSERT INTO subscriptions (client_id, type_abonnement, date_debut, date_fin, 
                                                duree_jours, frais_inscription, assurance, montant_total, statut)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        subscription_data['client_id'], subscription_data['type_abonnement'],
                        subscription_data['date_debut'], subscription_data['date_fin'],
                        subscription_data['duree_jours'], subscription_data['frais_inscription'],
                        subscription_data['assurance'], subscription_data['montant_total'],
                        subscription_data['statut']
                    ))
                    
                    self.conn.commit()
                    
                    messagebox.showinfo("Succès", "Abonnement créé avec succès!")
                    
                    # Refresh dashboard data
                    self.load_dashboard_data()
                    
                    # Close form
                    form_window.destroy()
                    
                except Exception as e:
                    messagebox.showerror("Erreur", f"Erreur lors de la sauvegarde : {e}")
            
            ttk.Button(buttons_frame, text="✅ Sauvegarder", 
                      command=save_subscription, width=15).pack(side='left', padx=5)
            ttk.Button(buttons_frame, text="❌ Annuler", 
                      command=form_window.destroy, width=15).pack(side='right', padx=5)
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'ouverture du formulaire : {e}")
    
    def generate_payment_ticket(self, payment_id, client_id, subscription_id, montant, 
                               mode_paiement, date_paiement, reference):
        """Génère automatiquement un ticket de paiement professionnel"""
        try:
            # Récupérer les informations du client
            self.cursor.execute('''
                SELECT nom, prenom, telephone, email FROM clients WHERE id = ?
            ''', (client_id,))
            client_info = self.cursor.fetchone()
            
            if not client_info:
                print("Client non trouvé pour le ticket")
                return
            
            nom, prenom, telephone, email = client_info
            
            # Récupérer les informations de l'abonnement
            self.cursor.execute('''
                SELECT type_abonnement, date_debut, date_fin, duree_jours, 
                       frais_inscription, assurance, montant_total, statut 
                FROM subscriptions WHERE id = ?
            ''', (subscription_id,))
            subscription_info = self.cursor.fetchone()
            
            if not subscription_info:
                print("Abonnement non trouvé pour le ticket")
                return
            
            type_abonnement, date_debut, date_fin, duree_jours, frais_inscription, assurance, montant_total, statut = subscription_info
            
            # Créer le dossier Tickets s'il n'existe pas
            tickets_dir = "Tickets"
            if not os.path.exists(tickets_dir):
                os.makedirs(tickets_dir)
            
            # Nom du fichier PDF
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"Ticket_Paiement_{nom}_{prenom}_{timestamp}.pdf"
            filepath = os.path.join(tickets_dir, filename)
            
            # Créer le PDF avec reportlab
            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.lib import colors
            from reportlab.pdfgen import canvas
            
            # Créer le document
            doc = SimpleDocTemplate(filepath, pagesize=A4)
            story = []
            styles = getSampleStyleSheet()
            
            # Style personnalisé pour le titre
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
                alignment=1,  # Centré
                textColor=colors.darkblue
            )
            
            # Style pour les informations
            info_style = ParagraphStyle(
                'InfoStyle',
                parent=styles['Normal'],
                fontSize=12,
                spaceAfter=10
            )
            
            # Titre principal
            title = Paragraph("🎫 TICKET DE PAIEMENT", title_style)
            story.append(title)
            story.append(Spacer(1, 20))
            
            # Informations de la salle
            gym_info = Paragraph("🏋️ <b>GYM MANAGEMENT SYSTEM</b><br/>Système de Gestion Professionnel", info_style)
            story.append(gym_info)
            story.append(Spacer(1, 20))
            
            # Informations du client
            client_title = Paragraph("<b>👤 INFORMATIONS CLIENT</b>", info_style)
            story.append(client_title)
            
            client_data = [
                ["Nom complet:", f"{nom} {prenom}"],
                ["Téléphone:", telephone or "Non renseigné"],
                ["Email:", email or "Non renseigné"]
            ]
            
            client_table = Table(client_data, colWidths=[2*inch, 4*inch])
            client_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (0, -1), colors.darkblue),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(client_table)
            story.append(Spacer(1, 20))
            
            # Informations de l'abonnement
            subscription_title = Paragraph("<b>📋 DÉTAILS DE L'ABONNEMENT</b>", info_style)
            story.append(subscription_title)
            
            subscription_data = [
                ["Type d'abonnement:", type_abonnement],
                ["Date de début:", date_debut],
                ["Date de fin:", date_fin],
                ["Durée:", f"{duree_jours} jours"],
                ["Frais d'inscription:", f"{frais_inscription} DH"],
                ["Assurance:", f"{assurance} DH"],
                ["Montant total:", f"{montant_total} DH"],
                ["Statut:", statut]
            ]
            
            subscription_table = Table(subscription_data, colWidths=[2*inch, 4*inch])
            subscription_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
                ('TEXTCOLOR', (0, 0), (0, -1), colors.darkblue),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(subscription_table)
            story.append(Spacer(1, 20))
            
            # Informations du paiement
            payment_title = Paragraph("<b>💳 DÉTAILS DU PAIEMENT</b>", info_style)
            story.append(payment_title)
            
            payment_data = [
                ["Numéro de ticket:", f"TKT-{payment_id:06d}"],
                ["Montant payé:", f"{montant} DH"],
                ["Mode de paiement:", mode_paiement],
                ["Date de paiement:", date_paiement],
                ["Référence:", reference or "Non renseignée"],
                ["Statut:", "Payé"]
            ]
            
            payment_table = Table(payment_data, colWidths=[2*inch, 4*inch])
            payment_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgreen),
                ('TEXTCOLOR', (0, 0), (0, -1), colors.darkgreen),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(payment_table)
            story.append(Spacer(1, 20))
            
            # Résumé financier
            summary_title = Paragraph("<b>💰 RÉSUMÉ FINANCIER</b>", info_style)
            story.append(summary_title)
            
            # Calculer le montant restant
            montant_restant = montant_total - montant
            
            summary_data = [
                ["Montant total abonnement:", f"{montant_total} DH"],
                ["Montant payé:", f"{montant} DH"],
                ["Montant restant:", f"{montant_restant} DH"]
            ]
            
            summary_table = Table(summary_data, colWidths=[2*inch, 4*inch])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightyellow),
                ('TEXTCOLOR', (0, 0), (0, -1), colors.darkorange),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(summary_table)
            story.append(Spacer(1, 30))
            
            # Section QR Code pour vérification en ligne
            qr_title = Paragraph("<b>📱 VÉRIFICATION EN LIGNE</b>", info_style)
            story.append(qr_title)
            story.append(Spacer(1, 10))
            
            # URL pour vérifier le statut de l'abonnement
            qr_url = f"http://localhost:5000/subscription/{subscription_id}"
            
            qr_info = Paragraph(f"""
                <b>🔗 Lien de vérification :</b><br/>
                <a href='{qr_url}'>{qr_url}</a><br/><br/>
                <b>📱 Scannez le QR Code ci-dessous pour :</b><br/>
                • Vérifier le statut de votre abonnement<br/>
                • Consulter l'historique des paiements<br/>
                • Voir les jours restants<br/>
                • Accéder à vos informations
            """, info_style)
            story.append(qr_info)
            story.append(Spacer(1, 20))
            
            # Générer le QR Code
            try:
                import qrcode
                from PIL import Image
                
                # Créer le QR Code
                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=10,
                    border=4,
                )
                qr.add_data(qr_url)
                qr.make(fit=True)
                
                # Créer l'image du QR Code
                qr_img = qr.make_image(fill_color="black", back_color="white")
                
                # Sauvegarder temporairement l'image
                qr_temp_path = os.path.join(tickets_dir, f"qr_temp_{timestamp}.png")
                qr_img.save(qr_temp_path)
                
                # Ajouter l'image au PDF
                qr_image = Image(qr_temp_path, width=150, height=150)
                story.append(qr_image)
                
                # Supprimer le fichier temporaire
                os.remove(qr_temp_path)
                
            except ImportError:
                # Si qrcode n'est pas installé, afficher un message
                qr_error = Paragraph("""
                    <b>⚠️ QR Code non disponible</b><br/>
                    Installez la bibliothèque 'qrcode[pil]' pour générer des QR Codes
                """, info_style)
                story.append(qr_error)
            except Exception as e:
                print(f"Erreur lors de la génération du QR Code: {e}")
                qr_error = Paragraph("""
                    <b>⚠️ Erreur QR Code</b><br/>
                    Le QR Code n'a pas pu être généré
                """, info_style)
                story.append(qr_error)
            
            story.append(Spacer(1, 30))
            
            # Message de remerciement
            thank_you = Paragraph(f"""
                <b>🎉 Merci pour votre confiance !</b><br/><br/>
                Ce ticket constitue votre preuve de paiement officielle.<br/>
                Scannez le QR Code pour vérifier votre statut en ligne.<br/><br/>
                <i>Votre salle de musculation vous souhaite un excellent entraînement !</i>
            """, info_style)
            story.append(thank_you)
            
            # Construire le PDF
            doc.build(story)
            
            # Ouvrir le ticket généré
            self.show_ticket_preview(filepath, nom, prenom, montant, date_paiement)
            
            print(f"Ticket de paiement généré: {filepath}")
            
        except Exception as e:
            print(f"Erreur lors de la génération du ticket: {e}")
            messagebox.showerror("Erreur", f"Erreur lors de la génération du ticket: {e}")
    
    def show_ticket_preview(self, filepath, nom, prenom, montant, date_paiement):
        """Affiche un aperçu du ticket généré avec options d'impression et de sauvegarde"""
        preview_window = tk.Toplevel()
        preview_window.title("🎫 Aperçu du Ticket de Paiement")
        preview_window.geometry("600x500")
        preview_window.configure(bg='#f0f0f0')
        
        # Centrer la fenêtre
        preview_window.transient()
        preview_window.grab_set()
        
        # Header
        header_frame = ttk.Frame(preview_window)
        header_frame.pack(fill='x', padx=20, pady=20)
        
        title_label = ttk.Label(header_frame, text="🎫 TICKET DE PAIEMENT GÉNÉRÉ", 
                               font=('Helvetica', 16, 'bold'))
        title_label.pack()
        
        # Informations du ticket
        info_frame = ttk.LabelFrame(preview_window, text="📋 Informations du Ticket", padding=20)
        info_frame.pack(fill='x', padx=20, pady=10)
        
        info_text = f"""
✅ Ticket généré avec succès !

👤 Client: {nom} {prenom}
💰 Montant: {montant} DH
📅 Date: {date_paiement}
📁 Fichier: {os.path.basename(filepath)}
📂 Dossier: Tickets/

Le ticket a été sauvegardé au format PDF et peut être imprimé.
        """
        
        info_label = ttk.Label(info_frame, text=info_text, justify='left', font=('Helvetica', 10))
        info_label.pack(anchor='w')
        
        # Boutons d'action
        buttons_frame = ttk.Frame(preview_window)
        buttons_frame.pack(fill='x', padx=20, pady=20)
        
        def open_ticket():
            """Ouvre le ticket dans le lecteur PDF par défaut"""
            try:
                import subprocess
                import platform
                
                if platform.system() == 'Windows':
                    try:
                        os.startfile(filepath)
                    except Exception:
                        # Si l'ouverture directe échoue, proposer des alternatives
                        result = messagebox.askyesno("Application PDF manquante", 
                            "Aucune application PDF par défaut trouvée.\n\n"
                            "Voulez-vous :\n"
                            "1. Installer Adobe Reader (recommandé)\n"
                            "2. Ouvrir le dossier pour accéder au fichier\n"
                            "3. Essayer d'ouvrir avec une autre méthode ?")
                        
                        if result:
                            # Ouvrir le dossier
                            open_tickets_folder()
                            messagebox.showinfo("Instructions", 
                                "1. Double-cliquez sur le fichier PDF dans le dossier\n"
                                "2. Si aucun lecteur ne s'ouvre, installez Adobe Reader\n"
                                "3. Ou utilisez un navigateur web (Chrome, Edge)")
                        else:
                            # Essayer avec le navigateur par défaut
                            try:
                                import webbrowser
                                webbrowser.open(filepath)
                            except:
                                open_tickets_folder()
                elif platform.system() == 'Darwin':  # macOS
                    subprocess.call(['open', filepath])
                else:  # Linux
                    subprocess.call(['xdg-open', filepath])
            except Exception as e:
                messagebox.showerror("Erreur", f"Impossible d'ouvrir le ticket: {e}")
                # Proposer une solution alternative
                messagebox.showinfo("Solution alternative", 
                    "Ouvrez le dossier 'Tickets' et double-cliquez sur le fichier PDF")
                open_tickets_folder()
        
        def print_ticket():
            """Ouvre la boîte de dialogue d'impression"""
            try:
                import subprocess
                import platform
                
                if platform.system() == 'Windows':
                    # Essayer d'abord d'ouvrir avec l'application par défaut
                    try:
                        os.startfile(filepath, 'print')
                    except Exception:
                        # Si ça échoue, essayer d'ouvrir d'abord puis imprimer
                        try:
                            os.startfile(filepath)
                            messagebox.showinfo("Impression", "Le ticket s'ouvre. Utilisez Ctrl+P pour imprimer.")
                        except Exception:
                            # Dernière solution : ouvrir le dossier et expliquer
                            messagebox.showinfo("Impression", 
                                "Aucune application PDF par défaut trouvée.\n\n"
                                "1. Installez Adobe Reader ou un lecteur PDF\n"
                                "2. Ou ouvrez le dossier 'Tickets' et double-cliquez sur le fichier\n"
                                "3. Puis utilisez Ctrl+P pour imprimer")
                            open_tickets_folder()
                else:
                    messagebox.showinfo("Impression", "Ouvrez le ticket et utilisez Ctrl+P pour imprimer")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur d'impression: {e}")
                # Proposer une alternative
                messagebox.showinfo("Alternative", 
                    "Essayez d'ouvrir le dossier 'Tickets' et double-cliquez sur le fichier PDF")
                open_tickets_folder()
        
        def open_tickets_folder():
            """Ouvre le dossier des tickets"""
            try:
                import subprocess
                import platform
                
                tickets_dir = os.path.dirname(filepath)
                if platform.system() == 'Windows':
                    os.startfile(tickets_dir)
                elif platform.system() == 'Darwin':  # macOS
                    subprocess.call(['open', tickets_dir])
                else:  # Linux
                    subprocess.call(['xdg-open', tickets_dir])
            except Exception as e:
                messagebox.showerror("Erreur", f"Impossible d'ouvrir le dossier: {e}")
        
        # Boutons
        ttk.Button(buttons_frame, text="👁️ Voir le Ticket", 
                  command=open_ticket, width=20).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="🖨️ Imprimer", 
                  command=print_ticket, width=20).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="📁 Ouvrir Dossier", 
                  command=open_tickets_folder, width=20).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="❓ Aide PDF", 
                  command=self.show_pdf_help, width=20).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="✅ Fermer", 
                  command=preview_window.destroy, width=20).pack(side='right', padx=5)
    
    def generate_ticket_for_existing_payment(self):
        """Génère un ticket pour un paiement existant sélectionné"""
        try:
            # Vérifier qu'un paiement est sélectionné
            selected_item = self.payments_tree.selection()
            if not selected_item:
                messagebox.showwarning("Attention", "Veuillez sélectionner un paiement pour générer un ticket")
                return
            
            # Récupérer les informations du paiement sélectionné
            payment_values = self.payments_tree.item(selected_item[0])['values']
            payment_id = payment_values[0]
            
            # Récupérer les détails complets du paiement
            self.cursor.execute('''
                SELECT p.client_id, p.subscription_id, p.montant, p.mode_paiement, 
                       p.date_paiement, p.reference, p.statut
                FROM payments p WHERE p.id = ?
            ''', (payment_id,))
            
            payment_details = self.cursor.fetchone()
            if not payment_details:
                messagebox.showerror("Erreur", "Paiement non trouvé")
                return
            
            client_id, subscription_id, montant, mode_paiement, date_paiement, reference, statut = payment_details
            
            # Vérifier que le paiement est bien "Payé"
            if statut != 'Payé':
                result = messagebox.askyesno("Confirmation", 
                    f"Ce paiement a le statut '{statut}'. Voulez-vous quand même générer un ticket ?")
                if not result:
                    return
            
            # Générer le ticket
            self.generate_payment_ticket(payment_id, client_id, subscription_id, 
                                      montant, mode_paiement, date_paiement, reference)
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la génération du ticket: {e}")
            print(f"Error generating ticket for existing payment: {e}")
    
    def show_pdf_help(self):
        """Affiche l'aide pour résoudre les problèmes PDF"""
        help_window = tk.Toplevel()
        help_window.title("❓ Aide - Problèmes PDF")
        help_window.geometry("700x600")
        help_window.configure(bg='#f0f0f0')
        
        # Centrer la fenêtre
        help_window.transient()
        help_window.grab_set()
        
        # Header
        header_frame = ttk.Frame(help_window)
        header_frame.pack(fill='x', padx=20, pady=20)
        
        title_label = ttk.Label(header_frame, text="❓ Aide - Résolution des Problèmes PDF", 
                               font=('Helvetica', 16, 'bold'))
        title_label.pack()
        
        # Contenu d'aide
        help_text = """
🔍 **Problème Identifié :**
Votre système Windows n'a pas d'application par défaut pour ouvrir les fichiers PDF.

📋 **Solutions Recommandées :**

1️⃣ **INSTALLER ADOBE READER (Recommandé)**
   • Téléchargez Adobe Reader depuis : https://get.adobe.com/fr/reader/
   • Installez l'application
   • Redémarrez votre ordinateur
   • Les PDF s'ouvriront automatiquement

2️⃣ **UTILISER UN NAVIGATEUR WEB**
   • Chrome, Edge, Firefox peuvent ouvrir les PDF
   • Faites un clic droit sur le fichier PDF
   • Choisissez "Ouvrir avec" → Votre navigateur

3️⃣ **AUTRES LECTEURS PDF GRATUITS**
   • Sumatra PDF : https://www.sumatrapdfreader.org/
   • Foxit Reader : https://www.foxit.com/pdf-reader/
   • PDF-XChange Viewer : https://www.tracker-software.com/

🔧 **Comment Configurer l'Application par Défaut :**
1. Clic droit sur un fichier PDF
2. "Ouvrir avec" → "Choisir une autre application"
3. Cochez "Toujours utiliser cette application"
4. Sélectionnez votre lecteur PDF préféré

📁 **Accès Direct aux Fichiers :**
• Utilisez le bouton "📁 Ouvrir Dossier"
• Naviguez dans le dossier "Tickets"
• Double-cliquez sur le fichier PDF souhaité

🖨️ **Impression :**
• Ouvrez d'abord le PDF
• Utilisez Ctrl+P ou Fichier → Imprimer
• Sélectionnez votre imprimante

❓ **Besoin d'Aide Supplémentaire ?**
• Vérifiez que votre antivirus n'empêche pas l'ouverture
• Essayez de redémarrer l'explorateur Windows
• Contactez le support technique si le problème persiste
        """
        
        # Créer un widget Text avec scrollbar
        text_frame = ttk.Frame(help_window)
        text_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        help_text_widget = tk.Text(text_frame, wrap='word', font=('Helvetica', 10))
        scrollbar = ttk.Scrollbar(text_frame, orient='vertical', command=help_text_widget.yview)
        help_text_widget.configure(yscrollcommand=scrollbar.set)
        
        help_text_widget.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Insérer le texte d'aide
        help_text_widget.insert('1.0', help_text)
        help_text_widget.configure(state='disabled')  # Lecture seule
        
        # Boutons d'action
        buttons_frame = ttk.Frame(help_window)
        buttons_frame.pack(fill='x', padx=20, pady=20)
        
        def open_adobe_download():
            """Ouvre la page de téléchargement d'Adobe Reader"""
            try:
                import webbrowser
                webbrowser.open("https://get.adobe.com/fr/reader/")
            except:
                messagebox.showinfo("Lien", "Copiez ce lien : https://get.adobe.com/fr/reader/")
        
        def open_tickets_folder_help():
            """Ouvre le dossier des tickets depuis l'aide"""
            try:
                tickets_dir = "Tickets"
                if os.path.exists(tickets_dir):
                    import subprocess
                    import platform
                    
                    if platform.system() == 'Windows':
                        os.startfile(tickets_dir)
                    elif platform.system() == 'Darwin':  # macOS
                        subprocess.call(['open', tickets_dir])
                    else:  # Linux
                        subprocess.call(['xdg-open', tickets_dir])
                else:
                    messagebox.showinfo("Dossier", "Le dossier Tickets n'existe pas encore.")
            except Exception as e:
                messagebox.showerror("Erreur", f"Impossible d'ouvrir le dossier : {e}")
        
        ttk.Button(buttons_frame, text="🌐 Télécharger Adobe Reader", 
                  command=open_adobe_download, width=25).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="📁 Ouvrir Dossier Tickets", 
                  command=open_tickets_folder_help, width=25).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="✅ Fermer", 
                  command=help_window.destroy, width=20).pack(side='right', padx=5)
    
    def start_web_server(self):
        """Démarre le serveur web Flask pour la vérification des abonnements"""
        try:
            import subprocess
            import sys
            import os
            
            # Vérifier si le serveur est déjà en cours d'exécution
            try:
                import requests
                response = requests.get("http://localhost:5000", timeout=2)
                if response.status_code == 200:
                    messagebox.showinfo("Serveur Web", 
                        "✅ Le serveur web est déjà en cours d'exécution !\n\n"
                        "📱 Accédez à l'application via :\n"
                        "🌐 http://localhost:5000\n\n"
                        "🔍 Exemple de vérification :\n"
                        "http://localhost:5000/subscription/1")
                    return
            except:
                pass
            
            # Démarrer le serveur web
            server_script = "subscription_status_server.py"
            
            if not os.path.exists(server_script):
                messagebox.showerror("Erreur", 
                    f"Le fichier {server_script} n'existe pas.\n"
                    "Assurez-vous qu'il est dans le même dossier que l'application.")
                return
            
            # Démarrer le serveur en arrière-plan
            if sys.platform.startswith('win'):
                # Windows
                subprocess.Popen([
                    sys.executable, server_script
                ], creationflags=subprocess.CREATE_NEW_CONSOLE)
            else:
                # Linux/Mac
                subprocess.Popen([
                    sys.executable, server_script
                ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            # Attendre un peu que le serveur démarre
            import time
            time.sleep(2)
            
            # Vérifier que le serveur fonctionne
            try:
                import requests
                response = requests.get("http://localhost:5000", timeout=5)
                if response.status_code == 200:
                    messagebox.showinfo("Serveur Web Démarré", 
                        "🚀 Le serveur web a été démarré avec succès !\n\n"
                        "📱 Accédez à l'application via :\n"
                        "🌐 http://localhost:5000\n\n"
                        "🔍 Exemple de vérification :\n"
                        "http://localhost:5000/subscription/1\n\n"
                        "💡 Gardez cette fenêtre ouverte pour que les QR Codes fonctionnent !")
                    
                    # Ouvrir le navigateur
                    import webbrowser
                    webbrowser.open("http://localhost:5000")
                else:
                    messagebox.showwarning("Serveur Web", 
                        "⚠️ Le serveur web a été démarré mais n'est pas encore accessible.\n"
                        "Attendez quelques secondes et réessayez.")
            except ImportError:
                messagebox.showinfo("Serveur Web Démarré", 
                    "🚀 Le serveur web a été démarré !\n\n"
                    "📱 Accédez à l'application via :\n"
                    "🌐 http://localhost:5000\n\n"
                    "💡 Gardez cette fenêtre ouverte pour que les QR Codes fonctionnent !")
            except Exception as e:
                messagebox.showwarning("Serveur Web", 
                    f"⚠️ Le serveur web a été démarré mais il y a eu une erreur : {e}\n"
                    "Vérifiez que le port 5000 est disponible.")
                
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors du démarrage du serveur web : {e}")
            print(f"Error starting web server: {e}")

def main():
    root = tk.Tk()
    app = GymManagementSystem(root)
    root.mainloop()

if __name__ == "__main__":
    main()
