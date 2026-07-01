import customtkinter as ctk


class PatientManagement(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        ctk.CTkLabel(
            self,
            text="Patient Management",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=50)