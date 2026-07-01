import customtkinter as ctk

from components.doctor_table import (
    DoctorTable
)

from services.doctor_service import (
    DoctorService
)

app = ctk.CTk()

app.geometry("1400x700")

table = DoctorTable(app)

table.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

doctors = (
    DoctorService
    .get_all_doctors()
)

table.load_data(
    doctors
)

app.mainloop()
