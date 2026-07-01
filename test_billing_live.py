import sys, os
sys.path.append(os.path.abspath('.'))

import customtkinter as ctk
from utils.session_manager import SessionManager
from screens.reports.reports_screen import ReportsScreen

SessionManager.create_session(1, 'AdminUser', 'Administrator')

app = ctk.CTk()
app.geometry("800x600")

# Test instantiation
print("Initializing ReportsScreen...")
screen = ReportsScreen(app)
screen.pack(fill="both", expand=True)
print("ReportsScreen initialized successfully!")

# Test one refresh manually
screen.refresh_all()
print("refresh_all() called successfully!")
