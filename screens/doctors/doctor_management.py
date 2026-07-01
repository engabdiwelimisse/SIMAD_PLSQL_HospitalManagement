import customtkinter as ctk


class DoctorManagement(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        ctk.CTkLabel(
            self,
            text="Doctor Management",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=50)