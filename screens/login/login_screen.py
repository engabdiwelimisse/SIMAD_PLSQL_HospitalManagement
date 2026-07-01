import customtkinter as ctk

from services.auth_service import AuthService
from utils.session_manager import SessionManager
from utils.messagebox_helper import (
    show_error,
    show_success
)

from screens.dashboard.main_app import MainApp

class LoginScreen(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(
            fill="both",
            expand=True
        )
        self.build_ui()

    def build_ui(self):
        title = ctk.CTkLabel(
            self,
            text="Hospital Management System",
            font=("Segoe UI", 28, "bold")
        )
        title.pack(pady=(60, 20))

        subtitle = ctk.CTkLabel(
            self,
            text="Secure Healthcare Management",
            font=("Segoe UI", 14)
        )
        subtitle.pack(pady=(0, 30))

        self.username_entry = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Username"
        )
        self.username_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Password",
            show="*"
        )
        self.password_entry.pack(pady=10)

        self.show_password_var = ctk.BooleanVar()

        show_password = ctk.CTkCheckBox(
            self,
            text="Show Password",
            variable=self.show_password_var,
            command=self.toggle_password
        )
        show_password.pack(pady=10)

        login_btn = ctk.CTkButton(
            self,
            text="LOGIN",
            width=300,
            command=self.login
        )
        login_btn.pack(pady=10)

        signup_btn = ctk.CTkButton(
            self,
            text="CREATE NEW ACCOUNT",
            width=300,
            fg_color="#10B981",
            hover_color="#059669",
            command=self.show_signup
        )
        signup_btn.pack(pady=10)

        exit_btn = ctk.CTkButton(
            self,
            text="EXIT",
            width=300,
            fg_color="red",
            command=self.parent.destroy
        )
        exit_btn.pack(pady=10)

        self.parent.bind(
            "<Return>",
            lambda event: self.login()
        )

    def toggle_password(self):
        if self.show_password_var.get():
            self.password_entry.configure(
                show=""
            )
        else:
            self.password_entry.configure(
                show="*"
            )

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username:
            show_error(
                "Username is required."
            )
            return

        if not password:
            show_error(
                "Password is required."
            )
            return

        user = AuthService.login(
            username,
            password
        )

        if user:
            # Map database role names if necessary (e.g. Admin -> Administrator for ReportsScreen tab compatibility)
            role_name = user[2]
            if role_name == "Admin":
                role_name = "Administrator"

            SessionManager.create_session(
                user[0],  # user_id
                user[1],  # username
                role_name # role_name
            )

            self.destroy()
            MainApp(self.parent)
        else:
            show_error(
                "Invalid username or password."
            )

    def show_signup(self):
        from screens.login.signup_screen import SignUpScreen
        self.destroy()
        SignUpScreen(self.parent, self.go_back_to_login)

    def go_back_to_login(self):
        # Destroys SignUpScreen and recreates LoginScreen
        for widget in self.parent.winfo_children():
            widget.destroy()
        LoginScreen(self.parent)