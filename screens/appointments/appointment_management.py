import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import DateEntry

from components.appointment_table import AppointmentTable
from services.appointment_service import AppointmentService
from utils.session_manager import SessionManager

class AppointmentManagement(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)
        self.selected_appointment_id = None
        self.patient_map = {}
        self.doctor_map = {}

        self.role = SessionManager.current_role
        self.user_id = SessionManager.current_user_id

        self.build_ui()
        self.load_dropdowns()
        self.load_appointments()

    def build_ui(self):
        self.pack_propagate(False)

        title_label = ctk.CTkLabel(
            self,
            text="📅 Appointment Management",
            font=("Segoe UI", 18, "bold")
        )
        title_label.pack(padx=20, pady=(20, 10), anchor="w")

        # Search Frame
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.pack(fill="x", padx=20)

        self.search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search by Patient, Doctor or ID")
        self.search_entry.pack(side="left", fill="x", expand=True, pady=10)
        self.search_entry.bind("<Return>", lambda event: self.search_appointments())

        self.search_button = ctk.CTkButton(search_frame, text="🔍 Search", width=100, command=self.search_appointments)
        self.search_button.pack(side="left", padx=10, pady=10)

        self.status_filter_combo = ctk.CTkComboBox(
            search_frame,
            values=["All", "Requested", "Scheduled", "Completed", "Cancelled"],
            width=150
        )
        self.status_filter_combo.set("All")
        self.status_filter_combo.pack(side="left", padx=10, pady=10)

        self.reset_filters_btn = ctk.CTkButton(search_frame, text="Reset", width=80, command=self.reset_filters)
        self.reset_filters_btn.pack(side="left", padx=10, pady=10)

        # Form Frame
        form_frame = ctk.CTkFrame(self, fg_color="transparent")
        form_frame.pack(fill="x", padx=20, pady=(0, 10))

        # Row 0: Patient & Date
        ctk.CTkLabel(form_frame, text="Patient").grid(row=0, column=0, padx=15, pady=8, sticky="w")
        self.patient_combo = ctk.CTkComboBox(form_frame, values=["Select Patient"], width=250)
        self.patient_combo.grid(row=0, column=1, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(form_frame, text="Date").grid(row=0, column=2, padx=15, pady=8, sticky="w")
        
        # Using tkcalendar DateEntry for a native dropdown calendar UI
        self.date_picker = DateEntry(form_frame, width=38, background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd', font=("Segoe UI", 10))
        self.date_picker.grid(row=0, column=3, padx=10, pady=8, sticky="w")
        self.date_picker.bind("<<DateEntrySelected>>", self.update_time_slots)

        # Row 1: Doctor & Time
        ctk.CTkLabel(form_frame, text="Doctor").grid(row=1, column=0, padx=15, pady=8, sticky="w")
        self.doctor_combo = ctk.CTkComboBox(form_frame, values=["Select Doctor"], width=250, command=self.update_time_slots)
        self.doctor_combo.grid(row=1, column=1, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(form_frame, text="Time").grid(row=1, column=2, padx=15, pady=8, sticky="w")
        
        # Using a combo box for time selection
        time_slots = [
            "08:00", "08:30", "09:00", "09:30", "10:00", "10:30", 
            "11:00", "11:30", "12:00", "12:30", "13:00", "13:30", 
            "14:00", "14:30", "15:00", "15:30", "16:00", "16:30", 
            "17:00", "17:30", "18:00"
        ]
        self.time_combo = ctk.CTkComboBox(form_frame, values=time_slots, width=250)
        self.time_combo.grid(row=1, column=3, padx=10, pady=8, sticky="w")
        self.time_combo.set("09:00")

        # Row 2: Status
        ctk.CTkLabel(form_frame, text="Status").grid(row=2, column=0, padx=15, pady=8, sticky="w")
        self.status_combo = ctk.CTkComboBox(form_frame, values=["Requested", "Scheduled", "Completed", "Cancelled"], width=250)
        self.status_combo.set("Scheduled")
        self.status_combo.grid(row=2, column=1, padx=10, pady=8, sticky="ew")

        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_columnconfigure(3, weight=1)

        # Action Buttons
        button_frame = ctk.CTkFrame(self, fg_color="transparent", height=70)
        button_frame.pack(fill="x", padx=20, pady=10)
        button_frame.pack_propagate(False)

        self.add_btn = ctk.CTkButton(button_frame, text="➕ Create", width=140, command=self.create_appointment)
        self.add_btn.pack(side="left", padx=8)

        self.update_btn = ctk.CTkButton(button_frame, text="✏️ Update", width=140, command=self.update_appointment)
        self.update_btn.pack(side="left", padx=8)

        self.cancel_btn = ctk.CTkButton(button_frame, text="🚫 Cancel", width=140, command=self.cancel_appointment)
        self.cancel_btn.pack(side="left", padx=8)

        self.clear_btn = ctk.CTkButton(button_frame, text="🧹 Clear", width=140, command=self.clear_form)
        self.clear_btn.pack(side="left", padx=8)

        self.refresh_btn = ctk.CTkButton(button_frame, text="🔄 Refresh", width=140, command=self.refresh_appointments)
        self.refresh_btn.pack(side="left", padx=8)

        # Table
        table_frame = ctk.CTkFrame(self, corner_radius=12)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        records_header = ctk.CTkLabel(
            table_frame,
            text="📋 Appointments Records",
            font=("Segoe UI", 18, "bold")
        )
        records_header.pack(anchor="w", padx=20, pady=(15, 5))

        self.count_label = ctk.CTkLabel(
            table_frame,
            text="Total Appointments: 0",
            font=("Segoe UI", 12)
        )
        self.count_label.pack(anchor="w", padx=20, pady=(0, 5))

        self.no_results_label = ctk.CTkLabel(
            table_frame,
            text="No appointments found.",
            font=("Segoe UI", 12),
            text_color="#6B7280"
        )
        self.no_results_label.pack(anchor="w", padx=20, pady=(0, 5))
        self.no_results_label.pack_forget()

        self.appointment_table = AppointmentTable(
            table_frame,
            select_callback=self.populate_form
        )
        self.appointment_table.pack(fill="both", expand=True)

        self.clear_form() # applies role restrictions

    def apply_role_restrictions(self):
        self.add_btn.configure(state="normal")
        self.clear_btn.configure(state="normal")
        
        if self.role == "Billing":
            self.add_btn.configure(state="disabled")
            self.update_btn.configure(state="disabled")
            self.cancel_btn.configure(state="disabled")
            self.clear_btn.configure(state="disabled")
            self.patient_combo.configure(state="disabled")
            self.doctor_combo.configure(state="disabled")
            self.date_picker.configure(state="disabled")
            self.time_combo.configure(state="disabled")
            self.status_combo.configure(state="disabled")
            
        elif self.role == "Doctor":
            for name, d_id in self.doctor_map.items():
                if d_id == self.user_id:
                    self.doctor_combo.set(name)
                    break
            self.doctor_combo.configure(state="disabled")

        elif self.role == "Patient":
            for name, p_id in self.patient_map.items():
                if p_id == self.user_id:
                    self.patient_combo.set(name)
                    break
            self.patient_combo.configure(state="disabled")
            self.status_combo.set("Requested")
            self.status_combo.configure(state="disabled")
            self.update_btn.configure(state="disabled")

    def load_dropdowns(self):
        success, msg, data = AppointmentService.get_dropdown_data()
        if success:
            patients = data["patients"]
            doctors = data["doctors"]

            self.patient_map = {name: p_id for p_id, name in patients}
            self.doctor_map = {name: d_id for d_id, name in doctors}

            p_names = list(self.patient_map.keys())
            d_names = list(self.doctor_map.keys())

            if p_names:
                self.patient_combo.configure(values=p_names)
            if d_names:
                self.doctor_combo.configure(values=d_names)
                
            self.patient_combo.set("Select Patient")
            self.doctor_combo.set("Select Doctor")
        else:
            messagebox.showerror("Database Error", msg)

    def load_appointments(self):
        success, msg, appointments = AppointmentService.get_all_appointments(self.role, self.user_id)
        if success:
            self.appointment_table.load_data(appointments)
            self.count_label.configure(text=f"Total Appointments: {len(appointments)}")
            if appointments:
                self.no_results_label.pack_forget()
            else:
                self.no_results_label.pack()
            self.update_btn.configure(state="disabled")
            self.cancel_btn.configure(state="disabled")
        else:
            messagebox.showerror("Error", msg)

    def search_appointments(self):
        search_text = self.search_entry.get().strip()
        status = self.status_filter_combo.get()

        success, msg, appointments = AppointmentService.search_appointments(
            search_text, status, self.role, self.user_id
        )
        if success:
            self.appointment_table.load_data(appointments)
            self.count_label.configure(text=f"Total Appointments: {len(appointments)}")
            if appointments:
                self.no_results_label.pack_forget()
            else:
                self.no_results_label.pack()
            self.update_btn.configure(state="disabled")
            self.cancel_btn.configure(state="disabled")
        else:
            messagebox.showerror("Error", msg)

    def reset_filters(self):
        self.search_entry.delete(0, "end")
        self.status_filter_combo.set("All")
        self.load_appointments()

    def refresh_appointments(self):
        self.clear_form()
        self.load_dropdowns()
        self.load_appointments()

    def populate_form(self, values):
        if not values:
            return

        self.selected_appointment_id = int(values[0])
        
        self.patient_combo.set(values[1])
        self.doctor_combo.set(values[2])
        
        # values[3] is date "YYYY-MM-DD", values[4] is time "HH:MM"
        try:
            self.date_picker.set_date(values[3])
        except Exception:
            pass
            
        self.time_combo.set(values[4])
        self.status_combo.set(values[5])

        if self.role != "Billing":
            # If the appointment is already Cancelled or Completed, do not allow modifications
            if values[5] in ["Cancelled", "Completed"]:
                self.update_btn.configure(state="disabled")
                self.cancel_btn.configure(state="disabled")
            else:
                self.update_btn.configure(state="normal")
                self.cancel_btn.configure(state="normal")
                self.date_picker.configure(state="normal")
                self.time_combo.configure(state="normal")
                self.status_combo.configure(state="normal")

            # Always disable patient and doctor when an appointment is selected
            # because the database UPDATE_APPOINTMENT procedure does not support changing them.
            self.patient_combo.configure(state="disabled")
            self.doctor_combo.configure(state="disabled")

            if self.role == "Doctor":
                self.add_btn.configure(state="disabled")
            elif self.role == "Patient":
                self.add_btn.configure(state="disabled")
                self.update_btn.configure(state="disabled")
                self.status_combo.configure(state="disabled")

    def clear_form(self):
        self.selected_appointment_id = None
        
        if self.role != "Billing":
            self.patient_combo.configure(state="normal")
            
            if self.role != "Doctor":
                self.doctor_combo.configure(state="normal")
                
            self.date_picker.configure(state="normal")
            self.time_combo.configure(state="normal")
            self.status_combo.configure(state="normal")

            self.patient_combo.set("Select Patient")
            self.doctor_combo.set("Select Doctor")
            
            # Reset date to today
            import datetime
            self.date_picker.set_date(datetime.date.today())
            self.time_combo.set("09:00")
            
            if self.role == "Patient":
                self.status_combo.set("Requested")
            else:
                self.status_combo.set("Scheduled")

            self.update_btn.configure(state="disabled")
            self.cancel_btn.configure(state="disabled")
            
            self.apply_role_restrictions()
            self.update_time_slots()

    def update_time_slots(self, event=None):
        doctor_name = self.doctor_combo.get()
        if doctor_name == "Select Doctor":
            self.time_combo.configure(values=["Select Doctor First"])
            self.time_combo.set("Select Doctor First")
            return

        doctor_id = self.doctor_map.get(doctor_name)
        date_str = self.date_picker.get_date().strftime("%Y-%m-%d")

        # Exclude the currently selected appointment (if we are updating)
        success, available_slots, booked_slots = AppointmentService.get_available_times(
            doctor_id, date_str, exclude_appointment_id=self.selected_appointment_id
        )
        
        if success and available_slots:
            self.time_combo.configure(values=available_slots)
            
            # Preserve current time if it's valid for this doctor/date
            current_time = self.time_combo.get()
            if current_time not in available_slots:
                self.time_combo.set(available_slots[0])
                
            self.add_btn.configure(state="normal")
        else:
            # Check if weekend
            import datetime
            dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
            if dt.weekday() >= 5:
                self.time_combo.configure(values=["Weekend Closed"])
                self.time_combo.set("Weekend Closed")
            else:
                self.time_combo.configure(values=["Fully Booked"])
                self.time_combo.set("Fully Booked")
            self.add_btn.configure(state="disabled")

    def create_appointment(self):
        patient_name = self.patient_combo.get()
        doctor_name = self.doctor_combo.get()
        date_str = self.date_picker.get_date().strftime("%Y-%m-%d")
        time_str = self.time_combo.get()

        patient_id = self.patient_map.get(patient_name)
        doctor_id = self.doctor_map.get(doctor_name)

        success, msg = AppointmentService.schedule_appointment(patient_id, doctor_id, date_str, time_str, role=self.role)
        if success:
            messagebox.showinfo("Success", msg)
            self.load_appointments()
            self.clear_form()
        else:
            messagebox.showwarning("Failed", msg)

    def update_appointment(self):
        if not self.selected_appointment_id:
            return

        patient_name = self.patient_combo.get()
        patient_id = self.patient_map.get(patient_name)
        
        date_str = self.date_picker.get_date().strftime("%Y-%m-%d")
        time_str = self.time_combo.get()
        status = self.status_combo.get()

        success, msg = AppointmentService.update_appointment(self.selected_appointment_id, patient_id, date_str, time_str, status)
        if success:
            messagebox.showinfo("Success", msg)
            self.load_appointments()
            self.clear_form()
        else:
            messagebox.showwarning("Failed", msg)

    def cancel_appointment(self):
        if not self.selected_appointment_id:
            return

        confirm = messagebox.askyesno("Confirm Cancel", "Are you sure you want to cancel this appointment?")
        if not confirm:
            return

        success, msg = AppointmentService.cancel_appointment(self.selected_appointment_id)
        if success:
            messagebox.showinfo("Success", msg)
            self.load_appointments()
            self.clear_form()
        else:
            messagebox.showwarning("Failed", msg)