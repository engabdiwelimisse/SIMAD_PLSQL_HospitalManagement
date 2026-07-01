import customtkinter as ctk

from screens.doctors.doctor_screen import (
    DoctorScreen
)

app = ctk.CTk()

app.geometry("1600x900")

screen = DoctorScreen(app)

screen.pack(
    fill="both",
    expand=True
)

app.mainloop()
