import customtkinter as ctk
from utils.session_manager import SessionManager

class Sidebar(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        navigate_callback
    ):
        super().__init__(
            parent,
            width=220,
            corner_radius=0
        )
        self.navigate_callback = navigate_callback
        self.role = SessionManager.current_role
        self.build_sidebar()

    def build_sidebar(self):
        title = ctk.CTkLabel(
            self,
            text="🏥 HMS",
            font=("Segoe UI", 22, "bold")
        )
        title.pack(pady=20)

        # Base items
        all_items = [
            "Dashboard",
            "Patients",
            "Doctors",
            "Appointments",
            "Billing",
            "Reports",
            "Logout"
        ]

        # Determine visible menu items based on role
        if self.role in ["Super Admin", "Admin", "Administrator"]:
            menu_items = all_items
        elif self.role == "Doctor":
            menu_items = ["Dashboard", "Patients", "Appointments", "Reports", "Logout"]
        elif self.role == "Patient":
            menu_items = ["Dashboard", "My Profile", "Available Doctors", "Appointments", "Logout"]
        elif self.role == "Receptionist":
            menu_items = ["Dashboard", "Patients", "Doctors", "Appointments", "Logout"]
        elif self.role in ["Cashier", "Billing Officer", "Billing"]:
            menu_items = ["Dashboard", "Billing", "Reports", "Logout"]
        else:
            menu_items = ["Dashboard", "Logout"] # Safe default

        for item in menu_items:
            button = ctk.CTkButton(
                self,
                text=item,
                width=180,
                command=lambda x=item: self.navigate_callback(x)
            )
            button.pack(
                pady=5,
                padx=10
            )