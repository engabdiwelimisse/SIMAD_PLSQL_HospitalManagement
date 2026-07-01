import customtkinter as ctk

from screens.patients.patient_screen import (
    PatientScreen
)

app = ctk.CTk()

app.geometry("1400x900")

screen = PatientScreen(app)

screen.pack(
    fill="both",
    expand=True
)

app.mainloop()