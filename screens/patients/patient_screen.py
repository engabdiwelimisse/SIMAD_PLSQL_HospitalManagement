import customtkinter as ctk
from tkinter import filedialog, messagebox
from datetime import datetime

try:
    from tkcalendar import DateEntry
except ImportError:
    DateEntry = None

from components.patient_table import PatientTable

from services.patient_service import (
    PatientService
)


class PatientScreen(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        from utils.session_manager import SessionManager
        self.role = SessionManager.current_role
        self.user_id = SessionManager.current_user_id

        self.selected_patient_id = None

        self.build_ui()

        if self.role == "Patient":
            self.apply_patient_role_view()
        else:
            self.load_patients()

    def build_ui(self):

        self.pack_propagate(False)

        # =================================
        # TITLE
        # =================================

        title_label = ctk.CTkLabel(
            self,
            text="👤 Patient Management",
            font=("Segoe UI", 28, "bold")
        )

        title_label.pack(
            pady=(20, 10)
        )

        # =================================
        # SEARCH SECTION
        # =================================

        self.search_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        self.search_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.search_entry = ctk.CTkEntry(
            self.search_frame,
            width=400,
            placeholder_text="🔍 Search Patient by Name..."
        )

        self.search_entry.pack(
            side="left",
            padx=15,
            pady=15
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_patients()
        )

        self.search_btn = ctk.CTkButton(
            self.search_frame,
            text="🔍 Search",
            width=120,
            height=40,
            corner_radius=12,
            command=self.search_patients
        )

        self.search_btn.pack(
            side="left",
            padx=10,
            pady=15
        )

        # =================================
        # FORM SECTION
        # =================================

        form_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        form_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # FULL NAME

        ctk.CTkLabel(
            form_frame,
            text="Full Name"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.name_entry = ctk.CTkEntry(
            form_frame,
            width=300
        )

        self.name_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        # GENDER

        ctk.CTkLabel(
            form_frame,
            text="Gender"
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.gender_combo = ctk.CTkComboBox(
            form_frame,
            values=[
                "Male",
                "Female"
            ]
        )

        self.gender_combo.grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        self.gender_combo.set("Male")

        # DOB

        ctk.CTkLabel(
            form_frame,
            text="Date of Birth"
        ).grid(
            row=2,
            column=0,
            padx=15,
            pady=10,
            sticky="w"
        )

        if DateEntry is not None:

            self.dob_entry = DateEntry(
                form_frame,
                date_pattern="yyyy-mm-dd"
            )

        else:

            self.dob_entry = ctk.CTkEntry(
                form_frame,
                width=300,
                placeholder_text="YYYY-MM-DD"
            )

        self.dob_entry.grid(
            row=2,
            column=1,
            padx=10,
            pady=10
        )

        # PHONE

        ctk.CTkLabel(
            form_frame,
            text="Phone"
        ).grid(
            row=0,
            column=2,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.phone_entry = ctk.CTkEntry(
            form_frame,
            width=300
        )

        self.phone_entry.grid(
            row=0,
            column=3,
            padx=10,
            pady=10
        )

        # EMAIL

        ctk.CTkLabel(
            form_frame,
            text="Email"
        ).grid(
            row=1,
            column=2,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.email_entry = ctk.CTkEntry(
            form_frame,
            width=300
        )

        self.email_entry.grid(
            row=1,
            column=3,
            padx=10,
            pady=10
        )

        # ADDRESS

        ctk.CTkLabel(
            form_frame,
            text="Address"
        ).grid(
            row=2,
            column=2,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.address_entry = ctk.CTkEntry(
            form_frame,
            width=300
        )

        self.address_entry.grid(
            row=2,
            column=3,
            padx=10,
            pady=10
        )

        # =================================
        # BUTTONS
        # =================================

        button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent",
            height=70
        )

        button_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        button_frame.pack_propagate(False)

        self.add_btn = ctk.CTkButton(
            button_frame,
            text="➕ Add",
            width=180,
            height=40,
            corner_radius=12,
            command=self.add_patient
        )

        self.add_btn.pack(
            side="left",
            padx=10
        )

        self.update_btn = ctk.CTkButton(
            button_frame,
            text="✏️ Update",
            width=180,
            height=40,
            corner_radius=12,
            command=self.update_patient
        )

        self.update_btn.pack(
            side="left",
            padx=10
        )

        self.delete_btn = ctk.CTkButton(
            button_frame,
            text="🗑 Delete",
            width=180,
            height=40,
            corner_radius=12,
            command=self.delete_patient
        )


        self.delete_btn.pack(
            side="left",
            padx=10
        )

        self.clear_btn = ctk.CTkButton(
            button_frame,
            text="🧹 Clear",
            width=180,
            height=40,
            corner_radius=12,
            command=self.clear_form
        )

        self.clear_btn.pack(
            side="left",
            padx=10
        )

        self.refresh_btn = ctk.CTkButton(
            button_frame,
            text="🔄 Refresh",
            width=180,
            height=40,
            corner_radius=12,
            command=self.refresh_patients
        )

        self.refresh_btn.pack(
            side="left",
            padx=10
        )

        self.set_action_buttons_state(False)

        # =================================
        # TABLE
        # =================================

        self.table_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(10, 20)
        )

        ctk.CTkLabel(
            self.table_frame,
            text="📋 Patient Records",
            font=("Segoe UI", 18, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        self.patient_count_label = ctk.CTkLabel(
            self.table_frame,
            text="Total Patients: 0",
            font=("Segoe UI", 12)
        )

        self.patient_count_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 5)
        )

        self.no_results_label = ctk.CTkLabel(
            self.table_frame,
            text="No patients found.",
            font=("Segoe UI", 12),
            text_color="#6B7280"
        )

        self.no_results_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        self.no_results_label.pack_forget()

        self.patient_table = PatientTable(
            self.table_frame,
            self.populate_form
        )

        self.patient_table.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    def load_patients(self):

        patients = (
            PatientService
            .get_all_patients()
        )

        self.patient_table.load_data(
            patients
        )

        self.update_patient_count(len(patients))
        self.update_no_results(len(patients) == 0)

    def add_patient(self):

        try:

            date_of_birth = self.validate_patient_form()

            PatientService.add_patient(
                self.name_entry.get().strip(),
                self.gender_combo.get().strip(),
                date_of_birth,
                self.email_entry.get().strip(),
                self.phone_entry.get().strip(),
                self.address_entry.get().strip()
            )

            messagebox.showinfo(
                "Success",
                "Patient added successfully."
            )

            self.clear_form()

            self.load_patients()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def search_patients(self):

        search_text = (
            self.search_entry.get().strip()
        )

        if not search_text:

            self.load_patients()
            return

        patients = (
            PatientService
            .search_patients(search_text)
        )

        self.patient_table.load_data(
            patients
        )

        self.update_patient_count(len(patients))
        self.update_no_results(len(patients) == 0)

        if len(patients) == 0:
            messagebox.showinfo(
                "No Patients Found",
                "No patients were found matching your search."
            )

    def refresh_patients(self):

        self.search_entry.delete(
            0,
            "end"
        )

        self.load_patients()

    def clear_form(self):

        self.name_entry.delete(0, "end")

        self.gender_combo.set("Male")

        self.dob_entry.delete(0, "end")

        self.phone_entry.delete(0, "end")

        self.email_entry.delete(0, "end")

        self.address_entry.delete(0, "end")

        self.selected_patient_id = None
        self.set_action_buttons_state(False)

    def populate_form(
        self,
        values
    ):

        self.selected_patient_id = (
            values[0]
        )

        # Name

        self.name_entry.delete(
            0,
            "end"
        )

        self.name_entry.insert(
            0,
            values[1]
        )

        # Gender

        self.gender_combo.set(
            values[2]
        )

        # DOB

        self.dob_entry.delete(
            0,
            "end"
        )

        dob_value = values[3]
        if isinstance(dob_value, str):
            dob_value = dob_value.split(" ")[0]

        self.dob_entry.insert(
            0,
            dob_value
        )

        # Phone

        self.phone_entry.delete(
            0,
            "end"
        )

        self.phone_entry.insert(
            0,
            values[4]
        )

        # Address

        self.address_entry.delete(
            0,
            "end"
        )

        if values[5]:
            self.address_entry.insert(
                0,
                values[5]
            )

        # Email

        self.email_entry.delete(
            0,
            "end"
        )

        self.email_entry.insert(
            0,
            values[6]
        )

        self.set_action_buttons_state(True)

    def validate_patient_form(self):

        full_name = self.name_entry.get().strip()
        gender = self.gender_combo.get().strip()
        dob_text = self.dob_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()

        if not full_name:
            raise ValueError("Full Name is required.")

        if len(full_name) < 3:
            raise ValueError("Full Name must contain at least 3 characters.")

        if gender not in ["Male", "Female"]:
            raise ValueError("Gender is required.")

        if not dob_text:
            raise ValueError("Date of Birth is required.")

        try:
            date_of_birth = datetime.strptime(
                dob_text,
                "%Y-%m-%d"
            )
        except ValueError:
            raise ValueError("Date of Birth must be in YYYY-MM-DD format.")

        if date_of_birth.date() >= datetime.today().date():
            raise ValueError("Date of Birth must be in the past.")

        if not phone:
            raise ValueError("Phone is required.")

        if not phone.isdigit() or len(phone) < 8:
            raise ValueError("Phone number must contain only digits and be at least 8 characters long.")

        if not email:
            raise ValueError("Email is required.")

        if "@" not in email:
            raise ValueError("Invalid email format.")

        return date_of_birth

    def set_action_buttons_state(self, enabled):

        state = "normal" if enabled else "disabled"
        self.update_btn.configure(state=state)
        self.delete_btn.configure(state=state)

    def update_patient_count(self, count):

        self.patient_count_label.configure(
            text=f"Total Patients: {count}"
        )

    def update_no_results(self, show):

        if show:
            self.no_results_label.pack(
                anchor="w",
                padx=20,
                pady=(0, 10)
            )
        else:
            self.no_results_label.pack_forget()

    def update_patient(self):

        if not self.selected_patient_id:

            messagebox.showwarning(
                "Warning",
                "Select a patient first."
            )

            return

        try:

            date_of_birth = self.validate_patient_form()

            PatientService.update_patient(
                self.selected_patient_id,
                self.name_entry.get().strip(),
                self.gender_combo.get().strip(),
                date_of_birth,
                self.email_entry.get().strip(),
                self.phone_entry.get().strip(),
                self.address_entry.get().strip()
            )

            messagebox.showinfo(
                "Success",
                "Patient updated successfully."
            )

            self.load_patients()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def delete_patient(self):

        if not self.selected_patient_id:

            messagebox.showwarning(
                "Warning",
                "Select a patient first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this patient?"
        )

        if not confirm:
            return

        try:

            PatientService.delete_patient(
                self.selected_patient_id
            )

            messagebox.showinfo(
                "Success",
                "Patient deleted successfully."
            )

            self.clear_form()

            self.load_patients()

            self.selected_patient_id = None

        except Exception as e:

            messagebox.showerror(
                "Delete Failed",
                str(e)
            )

    def apply_patient_role_view(self):
        self.search_frame.pack_forget()
        self.table_frame.pack_forget()
        self.add_btn.pack_forget()
        self.delete_btn.pack_forget()
        self.clear_btn.pack_forget()
        self.refresh_btn.pack_forget()

        patient = PatientService.get_patient_by_id(self.user_id)
        if patient:
            self.selected_patient_id = patient[0]
            
            self.name_entry.delete(0, "end")
            self.name_entry.insert(0, patient[1])
            
            self.gender_combo.set(patient[2])
            
            dob_val = patient[3]
            if hasattr(self.dob_entry, "set_date"):
                self.dob_entry.set_date(dob_val)
            else:
                self.dob_entry.delete(0, "end")
                self.dob_entry.insert(0, str(dob_val))
                
            self.phone_entry.delete(0, "end")
            self.phone_entry.insert(0, patient[4])
            
            self.address_entry.delete(0, "end")
            if patient[5]:
                self.address_entry.insert(0, patient[5])
                
            self.email_entry.delete(0, "end")
            if patient[6]:
                self.email_entry.insert(0, patient[6])
                
            self.update_btn.configure(state="normal")
            self.update_btn.pack(side="top", pady=10, anchor="center")
