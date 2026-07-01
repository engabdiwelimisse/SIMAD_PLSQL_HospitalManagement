import customtkinter as ctk

from components.patient_table import (
    PatientTable
)

from services.patient_service import (
    PatientService
)


app = ctk.CTk()

app.geometry("1000x600")

table = PatientTable(app)

table.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

patients = (
    PatientService
    .get_all_patients()
)

table.load_data(
    patients
)

app.mainloop()