import customtkinter as ctk
from datetime import datetime

from utils.session_manager import SessionManager


class TopBar(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            height=70
        )

        self.build_ui()

    def build_ui(self):

        current_date = datetime.now().strftime(
            "%d-%b-%Y %I:%M %p"
        )

        welcome = ctk.CTkLabel(
            self,
            text=f"👋 Welcome, {SessionManager.current_username}",
            font=("Segoe UI", 18, "bold")
        )

        welcome.pack(
            side="left",
            padx=20,
            pady=20
        )

        role = ctk.CTkLabel(
            self,
            text=f"Role: {SessionManager.current_role}"
        )

        role.pack(
            side="left",
            padx=10
        )

        date_label = ctk.CTkLabel(
            self,
            text=current_date
        )

        date_label.pack(
            side="right",
            padx=20,
            pady=20
        )