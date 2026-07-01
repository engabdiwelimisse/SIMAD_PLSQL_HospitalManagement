import customtkinter as ctk
from tkinter import messagebox

from components.doctor_table import DoctorTable
from services.doctor_service import (
    DoctorService
)


class DoctorScreen(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        from utils.session_manager import SessionManager
        self.role = SessionManager.current_role
        self.user_id = SessionManager.current_user_id

        self.selected_doctor_id = None
        self.selected_doctor_name = None

        self.department_map = {}
        self.specialization_map = {}

        self.build_ui()

        # Use consolidated loader in D1
        self.load_dropdowns()
        self.load_doctors()

        if self.role == "Patient":
            self.apply_patient_role_view()

    def build_ui(self):

        self.pack_propagate(False)

        title_label = ctk.CTkLabel(
            self,
            text="👨‍⚕️ Doctor Management",
            font=("Segoe UI", 18, "bold")
        )

        title_label.pack(padx=20, pady=(20, 10), anchor="w")

        # Search
        self.search_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.search_frame.pack(fill="x", padx=20)

        self.search_entry = ctk.CTkEntry(self.search_frame, placeholder_text="Search doctors by name or id")
        self.search_entry.pack(side="left", fill="x", expand=True, pady=10)
        self.search_entry.bind(
            "<Return>",
            lambda event:
            self.search_doctors()
        )

        self.search_button = ctk.CTkButton(self.search_frame, text="🔍 Search", width=120, command=self.search_doctors)
        self.search_button.pack(side="left", padx=10, pady=10)

        self.department_filter_combo = ctk.CTkComboBox(
            self.search_frame,
            values=["All Departments"],
            width=200
        )
        self.department_filter_combo.set("All Departments")
        self.department_filter_combo.pack(side="left", padx=10, pady=10)

        self.specialization_filter_combo = ctk.CTkComboBox(
            self.search_frame,
            values=["All Specializations"],
            width=200
        )
        self.specialization_filter_combo.set("All Specializations")
        self.specialization_filter_combo.pack(side="left", padx=10, pady=10)

        self.reset_filters_btn = ctk.CTkButton(self.search_frame, text="Reset", width=100, command=self.reset_filters)
        self.reset_filters_btn.pack(side="left", padx=10, pady=10)

        # Form
        self.form_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.form_frame.pack(fill="x", padx=20, pady=(0, 10))

        # Name
        ctk.CTkLabel(self.form_frame, text="Full Name").grid(row=0, column=0, padx=15, pady=8, sticky="w")
        self.name_entry = ctk.CTkEntry(self.form_frame)
        self.name_entry.grid(row=0, column=1, padx=10, pady=8, sticky="ew")

        # Gender
        ctk.CTkLabel(self.form_frame, text="Gender").grid(row=1, column=0, padx=15, pady=8, sticky="w")
        self.gender_combo = ctk.CTkComboBox(self.form_frame, values=["Male", "Female"])
        self.gender_combo.grid(row=1, column=1, padx=10, pady=8, sticky="w")
        self.gender_combo.set("Male")

        # Phone
        ctk.CTkLabel(self.form_frame, text="Phone").grid(row=2, column=0, padx=15, pady=8, sticky="w")
        self.phone_entry = ctk.CTkEntry(self.form_frame)
        self.phone_entry.grid(row=2, column=1, padx=10, pady=8, sticky="ew")

        # Email
        ctk.CTkLabel(self.form_frame, text="Email").grid(row=3, column=0, padx=15, pady=8, sticky="w")
        self.email_entry = ctk.CTkEntry(self.form_frame)
        self.email_entry.grid(row=3, column=1, padx=10, pady=8, sticky="ew")

        # Department
        ctk.CTkLabel(self.form_frame, text="Department").grid(row=0, column=2, padx=15, pady=8, sticky="w")
        self.department_combo = ctk.CTkComboBox(self.form_frame, values=[""], width=250)
        self.department_combo.grid(row=0, column=3, padx=10, pady=8, sticky="w")

        # Specialization
        ctk.CTkLabel(self.form_frame, text="Specialization").grid(row=1, column=2, padx=15, pady=8, sticky="w")
        self.specialization_combo = ctk.CTkComboBox(self.form_frame, values=[""], width=250)
        self.specialization_combo.grid(row=1, column=3, padx=10, pady=8, sticky="w")

        # Make columns expand
        self.form_frame.grid_columnconfigure(1, weight=1)
        self.form_frame.grid_columnconfigure(3, weight=1)

        # Action buttons
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent", height=70)
        self.button_frame.pack(fill="x", padx=20, pady=10)
        self.button_frame.pack_propagate(False)

        self.add_btn = ctk.CTkButton(self.button_frame, text="➕ Add", width=140, command=self.add_doctor)
        self.add_btn.pack(side="left", padx=8)

        self.update_btn = ctk.CTkButton(self.button_frame, text="✏️ Update", width=140, command=self.update_doctor)
        self.update_btn.pack(side="left", padx=8)

        self.delete_btn = ctk.CTkButton(self.button_frame, text="🗑 Delete", width=140, command=self.delete_doctor)
        self.delete_btn.pack(side="left", padx=8)

        self.clear_btn = ctk.CTkButton(self.button_frame, text="🧹 Clear", width=140, command=self.clear_form)
        self.clear_btn.pack(side="left", padx=8)

        self.refresh_btn = ctk.CTkButton(self.button_frame, text="🔄 Refresh", width=140, command=self.refresh_doctors)
        self.refresh_btn.pack(side="left", padx=8)

        self.update_btn.configure(
            state="disabled"
        )

        self.delete_btn.configure(
            state="disabled"
        )

        # Table
        table_frame = ctk.CTkFrame(self, corner_radius=12)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        records_header = ctk.CTkLabel(
            table_frame,
            text="📋 Doctor Records",
            font=("Segoe UI", 18, "bold")
        )
        records_header.pack(anchor="w", padx=20, pady=(15, 5))

        self.doctor_count_label = ctk.CTkLabel(
            table_frame,
            text="Total Doctors: 0",
            font=("Segoe UI", 12)
        )
        self.doctor_count_label.pack(anchor="w", padx=20, pady=(0, 5))

        self.no_results_label = ctk.CTkLabel(
            table_frame,
            text="No doctors found.",
            font=("Segoe UI", 12),
            text_color="#6B7280"
        )
        self.no_results_label.pack(anchor="w", padx=20, pady=(0, 5))
        self.no_results_label.pack_forget()

        self.doctor_table = DoctorTable(
            table_frame,
            select_callback=
            self.populate_form
        )
        self.doctor_table.pack(fill="both", expand=True)

        self.set_action_buttons_state(False)

    def set_action_buttons_state(self, enabled: bool):

        state = "normal" if enabled else "disabled"

        self.update_btn.configure(state=state)
        self.delete_btn.configure(state=state)

    def load_departments(self):

        try:
            departments = DoctorService.get_departments()

            names = []
            self.department_map = {}

            for dept in departments:
                dept_id, dept_name = dept
                names.append(dept_name)
                self.department_map[dept_name] = dept_id

            if names:
                self.department_combo.configure(values=names)
                self.department_combo.set("Select Department")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def load_specializations(self):

        try:
            specs = DoctorService.get_specializations()

            names = []
            self.specialization_map = {}

            for sp in specs:
                sp_id, sp_name = sp
                names.append(sp_name)
                self.specialization_map[sp_name] = sp_id

            if names:
                self.specialization_combo.configure(values=names)
                self.specialization_combo.set("Select Specialization")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def load_dropdowns(self):

        # wrapper to load both dropdowns
        self.load_departments()
        self.load_specializations()
        self.load_filter_options()

    def load_filter_options(self):

        department_names = ["All Departments"]
        specialization_names = ["All Specializations"]

        for dept_name in self.department_map:
            department_names.append(dept_name)

        for spec_name in self.specialization_map:
            specialization_names.append(spec_name)

        self.department_filter_combo.configure(
            values=department_names
        )
        self.department_filter_combo.set("All Departments")

        self.specialization_filter_combo.configure(
            values=specialization_names
        )
        self.specialization_filter_combo.set("All Specializations")

    def get_selected_filter_ids(self):

        department_id = None
        specialization_id = None

        department_name = self.department_filter_combo.get()
        specialization_name = self.specialization_filter_combo.get()

        if department_name != "All Departments" and department_name in self.department_map:
            department_id = self.department_map[department_name]

        if specialization_name != "All Specializations" and specialization_name in self.specialization_map:
            specialization_id = self.specialization_map[specialization_name]

        return department_id, specialization_id

    def load_doctors(self):

        try:
            doctors = DoctorService.get_all_doctors()
            self.doctor_table.load_data(doctors)
            self.doctor_count_label.configure(
                text=f"Total Doctors: {len(doctors)}"
            )
            if doctors:
                self.no_results_label.pack_forget()
            else:
                self.no_results_label.pack()
            self.set_action_buttons_state(False)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def refresh_doctors(self):
        self.clear_form()
        self.load_dropdowns()
        self.load_doctors()

    def reset_filters(self):
        self.search_entry.delete(0, "end")
        self.department_filter_combo.set("All Departments")
        self.specialization_filter_combo.set("All Specializations")
        self.load_doctors()

    def search_doctors(self):

        search_text = self.search_entry.get().strip()

        department_id, specialization_id = self.get_selected_filter_ids()

        if not search_text and not department_id and not specialization_id:
            self.load_doctors()
            return

        try:
            doctors = DoctorService.search_doctors(
                search_text,
                department_id,
                specialization_id
            )
            self.doctor_table.load_data(doctors)
            self.doctor_count_label.configure(
                text=f"Total Doctors: {len(doctors)}"
            )
            if doctors:
                self.no_results_label.pack_forget()
            else:
                self.no_results_label.pack()
            self.set_action_buttons_state(False)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def populate_form(self, values):

        if not values:
            return

        self.selected_doctor_id = int(values[0])
        self.selected_doctor_name = values[1]

        self.name_entry.delete(
            0,
            "end"
        )

        self.name_entry.insert(
            0,
            values[1]
        )

        self.gender_combo.set(
            values[2]
        )

        self.phone_entry.delete(
            0,
            "end"
        )

        self.phone_entry.insert(
            0,
            values[3]
        )

        self.email_entry.delete(
            0,
            "end"
        )

        self.email_entry.insert(
            0,
            values[4]
        )

        self.department_combo.set(
            values[5]
        )

        self.specialization_combo.set(
            values[6]
        )

        self.update_btn.configure(
            state="normal"
        )

        self.delete_btn.configure(
            state="normal"
        )

    def clear_form(self):

        self.selected_doctor_id = None
        self.name_entry.delete(0, "end")
        self.gender_combo.set("Male")
        self.phone_entry.delete(0, "end")
        self.email_entry.delete(0, "end")

        # Reset combos to placeholder values
        self.department_combo.set(
            "Select Department"
        )
        self.specialization_combo.set(
            "Select Specialization"
        )

        self.update_btn.configure(
            state="disabled"
        )

        self.delete_btn.configure(
            state="disabled"
        )

        self.set_action_buttons_state(False)

    def add_doctor(self):

        if not self.name_entry.get().strip():

            messagebox.showwarning(
                "Validation",
                "Full Name is required."
            )

            return

        if not self.phone_entry.get().strip():

            messagebox.showwarning(
                "Validation",
                "Phone is required."
            )

            return

        if not self.email_entry.get().strip():

            messagebox.showwarning(
                "Validation",
                "Email is required."
            )

            return

        if (
            self.department_combo.get()
            ==
            "Select Department"
        ):

            messagebox.showwarning(
                "Validation",
                "Please select a department."
            )

            return

        if (
            self.specialization_combo.get()
            ==
            "Select Specialization"
        ):

            messagebox.showwarning(
                "Validation",
                "Please select a specialization."
            )

            return

        try:
            department_name = (
                self.department_combo.get()
            )

            specialization_name = (
                self.specialization_combo.get()
            )

            department_id = (
                self.department_map[
                    department_name
                ]
            )

            specialization_id = (
                self.specialization_map[
                    specialization_name
                ]
            )

            DoctorService.add_doctor(
                self.name_entry.get(),
                self.gender_combo.get(),
                self.phone_entry.get(),
                self.email_entry.get(),
                department_id,
                specialization_id
            )

            messagebox.showinfo(
                "Success",
                "Doctor Added Successfully"
            )

            self.load_doctors()

            self.clear_form()

        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e)
            )

    def update_doctor(self):

        if not self.selected_doctor_id:

            messagebox.showwarning(
                "Warning",
                "Please select a doctor."
            )

            return

        if not self.name_entry.get().strip():

            messagebox.showwarning(
                "Validation",
                "Full Name is required."
            )

            return

        if not self.phone_entry.get().strip():

            messagebox.showwarning(
                "Validation",
                "Phone is required."
            )

            return

        if not self.email_entry.get().strip():

            messagebox.showwarning(
                "Validation",
                "Email is required."
            )

            return

        if (
            self.department_combo.get()
            ==
            "Select Department"
        ):

            messagebox.showwarning(
                "Validation",
                "Please select a department."
            )

            return

        if (
            self.specialization_combo.get()
            ==
            "Select Specialization"
        ):

            messagebox.showwarning(
                "Validation",
                "Please select a specialization."
            )

            return

        try:

            department_name = (
                self.department_combo.get()
            )

            specialization_name = (
                self.specialization_combo.get()
            )

            department_id = (
                self.department_map[
                    department_name
                ]
            )

            specialization_id = (
                self.specialization_map[
                    specialization_name
                ]
            )

            DoctorService.update_doctor(
                self.selected_doctor_id,
                self.name_entry.get(),
                self.gender_combo.get(),
                self.phone_entry.get(),
                self.email_entry.get(),
                department_id,
                specialization_id
            )

            messagebox.showinfo(
                "Success",
                "Doctor updated successfully."
            )

            self.clear_form()
            self.load_doctors()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def delete_doctor(self):

        if not self.selected_doctor_id:

            messagebox.showwarning(
                "Warning",
                "Please select a doctor."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this doctor?"
        )

        if not confirm:
            return

        try:

            DoctorService.delete_doctor(
                self.selected_doctor_id
            )

            messagebox.showinfo(
                "Success",
                "Doctor deleted successfully."
            )

            self.clear_form()
            self.load_doctors()
            self.selected_doctor_id = None

        except Exception as e:

            error_message = str(e)

            if "ORA-02292" in error_message:
                messagebox.showerror(
                    "Delete Failed",
                    "Cannot delete this doctor because related records exist. "
                    "Please remove appointments or linked records first."
                )
            else:
                messagebox.showerror(
                    "Delete Failed",
                    error_message
                )

    def apply_patient_role_view(self):
        self.form_frame.pack_forget()
        self.button_frame.pack_forget()

        self.check_availability_btn = ctk.CTkButton(
            self.search_frame, 
            text="📅 Check Available Times", 
            fg_color="#10B981", 
            hover_color="#059669",
            height=40,
            corner_radius=12,
            command=self.show_doctor_availability_popup
        )
        self.check_availability_btn.pack(side="left", padx=10, pady=10)

    def show_doctor_availability_popup(self):
        if not self.selected_doctor_id:
            messagebox.showwarning("Warning", "Please select a doctor from the table first.")
            return
            
        popup = ctk.CTkToplevel(self)
        popup.title(f"Availability - Dr. {self.selected_doctor_name}")
        popup.geometry("400x500")
        popup.transient(self)
        popup.grab_set()
        popup.focus_set()
        
        ctk.CTkLabel(popup, text=f"Dr. {self.selected_doctor_name}", font=("Segoe UI", 16, "bold")).pack(pady=(20, 5))
        ctk.CTkLabel(popup, text="Select Date:", font=("Segoe UI", 11)).pack(pady=5)
        
        from tkcalendar import DateEntry
        date_picker = DateEntry(popup, width=20, background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd', font=("Segoe UI", 11))
        date_picker.pack(pady=5)
        
        slots_frame = ctk.CTkFrame(popup, fg_color="transparent")
        slots_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        slots_label = ctk.CTkLabel(slots_frame, text="Available Time Slots", font=("Segoe UI", 12, "bold"))
        slots_label.pack(pady=5)
        
        slots_listbox = ctk.CTkScrollableFrame(slots_frame)
        slots_listbox.pack(fill="both", expand=True)
        
        def refresh_popup_slots():
            for widget in slots_listbox.winfo_children():
                widget.destroy()
                
            date_str = date_picker.get_date().strftime("%Y-%m-%d")
            from services.appointment_service import AppointmentService
            success, available_slots, booked_slots = AppointmentService.get_available_times(
                self.selected_doctor_id, date_str
            )
            
            if success and available_slots:
                for slot in available_slots:
                    slot_btn = ctk.CTkButton(
                        slots_listbox, 
                        text=f"⏰ {slot} - Available", 
                        fg_color="#10B981",
                        state="disabled",
                        width=250
                    )
                    slot_btn.pack(pady=5, padx=10)
            else:
                import datetime
                dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
                msg = "Weekend Closed" if dt.weekday() >= 5 else "Fully Booked"
                lbl = ctk.CTkLabel(slots_listbox, text=msg, font=("Segoe UI", 12, "italic"), text_color="#EF4444")
                lbl.pack(pady=20)
                
        date_picker.bind("<<DateEntrySelected>>", lambda e: refresh_popup_slots())
        refresh_popup_slots()
        
        ctk.CTkButton(popup, text="Close", fg_color="#475569", hover_color="#334155", command=popup.destroy).pack(pady=15)
