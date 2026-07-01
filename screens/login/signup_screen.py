import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

from services.auth_service import AuthService
from database.repositories.doctor_repository import DoctorRepository
from utils.messagebox_helper import show_error, show_success

class SignUpScreen(ctk.CTkFrame):
    def __init__(self, parent, show_login_callback):
        super().__init__(parent)
        self.parent = parent
        self.show_login_callback = show_login_callback
        
        self.dept_map = {}
        self.spec_map = {}
        
        self.pack(fill="both", expand=True)
        self.build_ui()
        self.load_doctor_details()
        self.toggle_fields()

    def build_ui(self):
        # Title
        title = ctk.CTkLabel(
            self,
            text="Hospital Management System",
            font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=(30, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Create a New Account",
            font=("Segoe UI", 14)
        )
        subtitle.pack(pady=(0, 20))

        # Form Scrollable Area
        self.form_container = ctk.CTkScrollableFrame(self, width=450, height=450)
        self.form_container.pack(pady=10, fill="both", expand=True, padx=40)

        # Basic Account Fields
        ctk.CTkLabel(self.form_container, text="Account Credentials", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(5, 5))

        self.username_entry = ctk.CTkEntry(self.form_container, placeholder_text="Username")
        self.username_entry.pack(fill="x", pady=5)

        self.password_entry = ctk.CTkEntry(self.form_container, placeholder_text="Password", show="*")
        self.password_entry.pack(fill="x", pady=5)

        self.confirm_password_entry = ctk.CTkEntry(self.form_container, placeholder_text="Confirm Password", show="*")
        self.confirm_password_entry.pack(fill="x", pady=5)

        ctk.CTkLabel(self.form_container, text="Select Role", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.role_combo = ctk.CTkComboBox(self.form_container, values=["Patient", "Doctor", "Super Admin"], command=lambda x: self.toggle_fields())
        self.role_combo.set("Patient")
        self.role_combo.pack(fill="x", pady=5)

        # Container for extra details
        self.extra_frame = ctk.CTkFrame(self.form_container, fg_color="transparent")
        self.extra_frame.pack(fill="x", pady=10)

        # Bottom Buttons
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=(10, 20), fill="x", padx=40)

        self.register_btn = ctk.CTkButton(btn_frame, text="REGISTER ACCOUNT", command=self.register)
        self.register_btn.pack(fill="x", pady=5)

        self.back_btn = ctk.CTkButton(btn_frame, text="BACK TO LOGIN", fg_color="#475569", hover_color="#334155", command=self.show_login_callback)
        self.back_btn.pack(fill="x", pady=5)

    def load_doctor_details(self):
        depts = DoctorRepository.get_departments()
        specs = DoctorRepository.get_specializations()
        
        self.dept_map = {name: d_id for d_id, name in depts}
        self.spec_map = {name: s_id for s_id, name in specs}

    def toggle_fields(self):
        # Clear extra frame
        for widget in self.extra_frame.winfo_children():
            widget.destroy()

        role = self.role_combo.get()

        if role == "Patient":
            ctk.CTkLabel(self.extra_frame, text="Patient Information", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(5, 5))
            
            self.full_name_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Full Name")
            self.full_name_entry.pack(fill="x", pady=3)

            self.gender_combo = ctk.CTkComboBox(self.extra_frame, values=["Male", "Female"])
            self.gender_combo.set("Male")
            self.gender_combo.pack(fill="x", pady=3)

            self.dob_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Date of Birth (YYYY-MM-DD)")
            self.dob_entry.pack(fill="x", pady=3)

            self.email_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Email Address")
            self.email_entry.pack(fill="x", pady=3)

            self.phone_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Phone Number")
            self.phone_entry.pack(fill="x", pady=3)

            self.address_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Home Address")
            self.address_entry.pack(fill="x", pady=3)

        elif role == "Doctor":
            ctk.CTkLabel(self.extra_frame, text="Doctor Information", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(5, 5))
            
            self.full_name_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Full Name")
            self.full_name_entry.pack(fill="x", pady=3)

            self.gender_combo = ctk.CTkComboBox(self.extra_frame, values=["Male", "Female"])
            self.gender_combo.set("Male")
            self.gender_combo.pack(fill="x", pady=3)

            self.phone_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Phone Number")
            self.phone_entry.pack(fill="x", pady=3)

            self.email_entry = ctk.CTkEntry(self.extra_frame, placeholder_text="Email Address")
            self.email_entry.pack(fill="x", pady=3)

            ctk.CTkLabel(self.extra_frame, text="Department").pack(anchor="w", pady=(5, 0))
            self.dept_combo = ctk.CTkComboBox(self.extra_frame, values=list(self.dept_map.keys()))
            self.dept_combo.pack(fill="x", pady=3)

            ctk.CTkLabel(self.extra_frame, text="Specialization").pack(anchor="w", pady=(5, 0))
            self.spec_combo = ctk.CTkComboBox(self.extra_frame, values=list(self.spec_map.keys()))
            self.spec_combo.pack(fill="x", pady=3)

    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        confirm_password = self.confirm_password_entry.get().strip()
        role = self.role_combo.get()

        if not username or not password or not confirm_password:
            show_error("Please enter username and passwords.")
            return

        if password != confirm_password:
            show_error("Passwords do not match.")
            return

        if role == "Super Admin":
            success, msg = AuthService.register_super_admin(username, password)
            if success:
                show_success(msg)
                self.show_login_callback()
            else:
                show_error(msg)

        elif role == "Patient":
            full_name = self.full_name_entry.get().strip()
            gender = self.gender_combo.get()
            dob_str = self.dob_entry.get().strip()
            email = self.email_entry.get().strip()
            phone = self.phone_entry.get().strip()
            address = self.address_entry.get().strip()

            if not full_name or not dob_str or not email or not phone or not address:
                show_error("Please fill out all patient fields.")
                return

            try:
                dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
            except ValueError:
                show_error("Date of Birth must be in YYYY-MM-DD format.")
                return

            success, msg = AuthService.register_patient(username, password, full_name, gender, dob, email, phone, address)
            if success:
                show_success(msg)
                self.show_login_callback()
            else:
                show_error(msg)

        elif role == "Doctor":
            full_name = self.full_name_entry.get().strip()
            gender = self.gender_combo.get()
            phone = self.phone_entry.get().strip()
            email = self.email_entry.get().strip()
            dept_name = self.dept_combo.get()
            spec_name = self.spec_combo.get()

            if not full_name or not phone or not email or not dept_name or not spec_name:
                show_error("Please fill out all doctor fields.")
                return

            dept_id = self.dept_map.get(dept_name)
            spec_id = self.spec_map.get(spec_name)

            success, msg = AuthService.register_doctor(username, password, full_name, gender, phone, email, dept_id, spec_id)
            if success:
                show_success(msg)
                self.show_login_callback()
            else:
                show_error(msg)
