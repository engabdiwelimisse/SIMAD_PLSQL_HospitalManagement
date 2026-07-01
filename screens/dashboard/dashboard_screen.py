import customtkinter as ctk
from datetime import datetime

from services.dashboard_service import (
    DashboardService
)

from components.dashboard_card import (
    DashboardCard
)

from components.pie_chart_widget import (
    PieChartWidget
)

from components.recent_activity_widget import (
    RecentActivityWidget
)

from components.revenue_chart_widget import (
    RevenueChartWidget
)

from components.quick_actions_widget import (
    QuickActionsWidget
)


class DashboardScreen(ctk.CTkScrollableFrame):

    def __init__(self, parent, navigate_callback=None):

        super().__init__(parent)

        self.navigate_callback = navigate_callback

        from utils.session_manager import SessionManager
        self.role = SessionManager.current_role
        self.user_id = SessionManager.current_user_id

        self.build_ui()
        self.auto_refresh()

    def build_ui(self):
        if self.role == "Patient":
            self.build_patient_ui()
            return
        elif self.role == "Doctor":
            self.build_doctor_ui()
            return
        elif self.role == "Receptionist":
            self.build_reception_ui()
            return

        stats = DashboardService.get_dashboard_stats()

        self.grid_columnconfigure(
            (0, 1, 2, 3, 4),
            weight=1
        )

        self.grid_rowconfigure(
            3,
            weight=1
        )

        # ==========================
        # TITLE
        # ==========================

        title = ctk.CTkLabel(
            self,
            text="🏥 HMS Dashboard",
            font=("Segoe UI", 30, "bold")
        )

        title.grid(
            row=0,
            column=0,
            columnspan=4,
            pady=20
        )

        refresh_btn = ctk.CTkButton(
            self,
            text="🔄 Refresh",
            width=120,
            command=self.refresh_dashboard
        )

        refresh_btn.grid(
            row=0,
            column=4,
            padx=20,
            sticky="e"
        )

        self.last_refresh_label = ctk.CTkLabel(
            self,
            text="Last refreshed: --",
            font=("Segoe UI", 10),
            text_color="#6B7280"
        )

        self.last_refresh_label.grid(
            row=1,
            column=0,
            columnspan=4,
            sticky="w",
            padx=20,
            pady=(0, 5)
        )

        self.update_refresh_time()

        # ==========================
        # KPI CARDS
        # ==========================

        DashboardCard(
            self,
            "Patients",
            stats["patients"],
            "👤",
            "#2563EB",
            stats["patients_pct"]
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        DashboardCard(
            self,
            "Doctors",
            stats["doctors"],
            "👨‍⚕️",
            "#22C55E",
            stats["doctors_pct"]
        ).grid(
            row=2,
            column=1,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        DashboardCard(
            self,
            "Appointments",
            stats["appointments"],
            "📅",
            "#F59E0B",
            stats["appointments_pct"]
        ).grid(
            row=2,
            column=2,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        DashboardCard(
            self,
            "Bills",
            stats["bills"],
            "💰",
            "#EF4444",
            stats["bills_pct"]
        ).grid(
            row=2,
            column=3,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        DashboardCard(
            self,
            "Revenue",
            f"${stats['revenue']}",
            "📈",
            "#8B5CF6",
            "Today"
        ).grid(
            row=2,
            column=4,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        # ==========================
        # ANALYTICS FRAME
        # ==========================

        analytics_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        analytics_frame.grid(
            row=3,
            column=0,
            columnspan=5,
            padx=20,
            pady=20,
            sticky="nsew"
        )

        analytics_frame.columnconfigure(
            0,
            weight=1
        )

        analytics_frame.columnconfigure(
            1,
            weight=1
        )

        analytics_frame.rowconfigure(
            0,
            weight=1
        )

        # ==========================
        # PIE CHART
        # ==========================

        status_data = (
            DashboardService
            .get_appointment_status()
        )

        pie_chart = PieChartWidget(
            analytics_frame,
            status_data
        )

        pie_chart.grid(
            row=0,
            column=0,
            padx=20,
            pady=20,
            sticky="nsew"
        )

        # ==========================
        # REVENUE CHART
        # ==========================

        revenue_data = (
            DashboardService
            .get_revenue_trend()
        )

        revenue_chart = RevenueChartWidget(
            analytics_frame,
            revenue_data
        )

        revenue_chart.grid(
            row=0,
            column=1,
            padx=20,
            pady=20,
            sticky="nsew"
        )

        # ==========================
        # ACTIVITY CENTER
        # ==========================

        patient_data = (
            DashboardService
            .get_recent_patients()
        )

        appointment_data = (
            DashboardService
            .get_recent_appointments()
        )

        recent_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        recent_frame.grid(
            row=4,
            column=0,
            columnspan=5,
            padx=20,
            pady=10,
            sticky="nsew"
        )

        recent_frame.columnconfigure(
            0,
            weight=1
        )

        recent_frame.columnconfigure(
            1,
            weight=1
        )

        patient_list = [
            row[0]
            for row in patient_data
        ]

        if not patient_list:
            patient_list = ["No recent patients found."]

        RecentActivityWidget(
            recent_frame,
            "👤 Recent Patients",
            patient_list
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        appointment_list = [
            f"#{row[0]} - {row[1]}"
            for row in appointment_data
        ]

        if not appointment_list:
            appointment_list = ["No recent appointments found."]

        RecentActivityWidget(
            recent_frame,
            "📅 Recent Appointments",
            appointment_list
        ).grid(
            row=0,
            column=1,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        # ==========================
        # QUICK ACTIONS
        # ==========================

        QuickActionsWidget(
            self,
            action_callback=self.handle_quick_action
        ).grid(
            row=5,
            column=0,
            columnspan=5,
            padx=20,
            pady=20,
            sticky="ew"
        )

    def handle_quick_action(self, action_text):

        if action_text == "+ Add Patient":
            if self.navigate_callback:
                self.navigate_callback("Patients")

    def refresh_dashboard(self):
        # Clear current widgets and rebuild UI
        for child in self.winfo_children():
            child.destroy()

        self.build_ui()

    def update_refresh_time(self):

        self.last_refresh_label.configure(
            text=f"Last refreshed: {datetime.now().strftime('%d-%b-%Y %I:%M %p')}"
        )

    def auto_refresh(self):
        self.refresh_dashboard()

        self.after(
            30000,
            self.auto_refresh
        )

    def build_patient_ui(self):
        from services.patient_service import PatientService
        from services.appointment_service import AppointmentService
        from services.billing_service import BillingService
        from components.dashboard_card import DashboardCard

        patient = PatientService.get_patient_by_id(self.user_id)
        patient_name = patient[1] if patient else "Patient"

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_columnconfigure((2, 3, 4), weight=0)

        title = ctk.CTkLabel(
            self,
            text=f"Welcome, {patient_name} 🏥",
            font=("Segoe UI", 28, "bold")
        )
        title.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 10),
            sticky="w",
            padx=20
        )

        refresh_btn = ctk.CTkButton(
            self,
            text="🔄 Refresh",
            width=120,
            command=self.refresh_dashboard
        )
        refresh_btn.grid(
            row=0,
            column=1,
            padx=20,
            pady=(20, 10),
            sticky="e"
        )

        self.last_refresh_label = ctk.CTkLabel(
            self,
            text="Last refreshed: --",
            font=("Segoe UI", 10),
            text_color="#6B7280"
        )
        self.last_refresh_label.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=(0, 15)
        )
        self.update_refresh_time()

        success_appts, _, appts = AppointmentService.get_all_appointments("Patient", self.user_id)
        if not success_appts or not appts:
            appts = []
            
        upcoming_count = sum(1 for a in appts if a[4] == "Scheduled")

        success_bills, bills = BillingService.get_patient_bills(self.user_id)
        if not success_bills or not bills:
            bills = []
            
        unpaid_count = sum(1 for b in bills if b[6] in ["Unpaid", "Partially Paid"])
        total_balance = sum(float(b[8]) for b in bills if b[6] in ["Unpaid", "Partially Paid"])

        # Cards
        DashboardCard(
            self,
            "My Upcoming Appointments",
            str(upcoming_count),
            "📅",
            "#F59E0B",
            "Scheduled"
        ).grid(
            row=2,
            column=0,
            padx=15,
            pady=10,
            sticky="nsew"
        )

        DashboardCard(
            self,
            "My Outstanding Balance",
            f"${total_balance:,.2f}",
            "💰",
            "#EF4444",
            f"{unpaid_count} unpaid bills"
        ).grid(
            row=2,
            column=1,
            padx=15,
            pady=10,
            sticky="nsew"
        )

        details_frame = ctk.CTkFrame(self, fg_color="transparent")
        details_frame.grid(
            row=3,
            column=0,
            columnspan=2,
            padx=15,
            pady=15,
            sticky="nsew"
        )
        details_frame.columnconfigure((0, 1), weight=1)

        # Left: Upcoming appointments
        appts_container = ctk.CTkFrame(details_frame, corner_radius=12)
        appts_container.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(appts_container, text="📅 Upcoming Appointments", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=15, pady=10)
        
        appts_scroll = ctk.CTkScrollableFrame(appts_container, height=200)
        appts_scroll.pack(fill="both", expand=True, padx=10, pady=5)
        
        upcoming_list = [a for a in appts if a[4] == "Scheduled"]
        if upcoming_list:
            for a in upcoming_list:
                appt_str = f"Dr. {a[2]} | {a[3]} | Status: {a[4]}"
                lbl = ctk.CTkLabel(appts_scroll, text=appt_str, font=("Segoe UI", 12), anchor="w")
                lbl.pack(fill="x", padx=10, pady=5)
        else:
            lbl = ctk.CTkLabel(appts_scroll, text="No upcoming appointments", font=("Segoe UI", 11, "italic"), text_color="#6B7280")
            lbl.pack(pady=20)

        # Right: Pending bills
        bills_container = ctk.CTkFrame(details_frame, corner_radius=12)
        bills_container.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(bills_container, text="💰 Pending Bills", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=15, pady=10)
        
        bills_scroll = ctk.CTkScrollableFrame(bills_container, height=200)
        bills_scroll.pack(fill="both", expand=True, padx=10, pady=5)
        
        pending_bills = [b for b in bills if b[6] in ["Unpaid", "Partially Paid"]]
        if pending_bills:
            for b in pending_bills:
                bill_str = f"Bill #{b[0]} | Date: {b[5]} | Total: ${b[4]:.2f} | Balance: ${b[8]:.2f}"
                lbl = ctk.CTkLabel(bills_scroll, text=bill_str, font=("Segoe UI", 12), anchor="w")
                lbl.pack(fill="x", padx=10, pady=5)
        else:
            lbl = ctk.CTkLabel(bills_scroll, text="No unpaid bills", font=("Segoe UI", 11, "italic"), text_color="#6B7280")
            lbl.pack(pady=20)

        # Quick Actions
        quick_actions_frame = ctk.CTkFrame(self, corner_radius=12)
        quick_actions_frame.grid(
            row=4,
            column=0,
            columnspan=2,
            padx=15,
            pady=15,
            sticky="ew"
        )
        ctk.CTkLabel(quick_actions_frame, text="⚡ Quick Actions", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=15, pady=10)
        
        actions_subframe = ctk.CTkFrame(quick_actions_frame, fg_color="transparent")
        actions_subframe.pack(fill="x", padx=10, pady=(0, 10))
        
        btn_appt = ctk.CTkButton(
            actions_subframe,
            text="📅 Book Appointment",
            command=lambda: self.navigate_callback("Appointments") if self.navigate_callback else None
        )
        btn_appt.pack(side="left", padx=10, pady=5, expand=True, fill="x")
        
        btn_doctors = ctk.CTkButton(
            actions_subframe,
            text="👨‍⚕️ Available Doctors",
            command=lambda: self.navigate_callback("Available Doctors") if self.navigate_callback else None
        )
        btn_doctors.pack(side="left", padx=10, pady=5, expand=True, fill="x")
        
        btn_profile = ctk.CTkButton(
            actions_subframe,
            text="👤 My Profile",
            command=lambda: self.navigate_callback("My Profile") if self.navigate_callback else None
        )
        btn_profile.pack(side="left", padx=10, pady=5, expand=True, fill="x")

    def build_doctor_ui(self):
        from services.doctor_service import DoctorService
        from services.appointment_service import AppointmentService
        from components.dashboard_card import DashboardCard

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_columnconfigure((2, 3, 4), weight=0)

        doctor = DoctorService.get_doctor_by_id(self.user_id)
        doctor_name = doctor[1] if doctor else "Doctor"

        title = ctk.CTkLabel(
            self,
            text=f"Welcome, Dr. {doctor_name} 👨‍⚕️",
            font=("Segoe UI", 28, "bold")
        )
        title.grid(row=0, column=0, columnspan=2, pady=(20, 10), sticky="w", padx=20)

        refresh_btn = ctk.CTkButton(
            self,
            text="🔄 Refresh",
            width=120,
            command=self.refresh_dashboard
        )
        refresh_btn.grid(row=0, column=1, padx=20, pady=(20, 10), sticky="e")

        self.last_refresh_label = ctk.CTkLabel(
            self,
            text="Last refreshed: --",
            font=("Segoe UI", 10),
            text_color="#6B7280"
        )
        self.last_refresh_label.grid(row=1, column=0, columnspan=2, sticky="w", padx=20, pady=(0, 15))
        self.update_refresh_time()

        success, _, appts = AppointmentService.get_all_appointments(role="Doctor", logged_in_user_doctor_id=self.user_id)
        if not success or not appts:
            appts = []

        import datetime
        today_date = datetime.date.today()
        today_appts = []
        for a in appts:
            dt = None
            if hasattr(a[3], "date"):
                dt = a[3].date()
            elif isinstance(a[3], str):
                try:
                    dt = datetime.datetime.strptime(a[3].split()[0], "%Y-%m-%d").date()
                except Exception:
                    pass
            if dt == today_date and a[4] == "Scheduled":
                today_appts.append(a)

        unique_patients = len(set(a[1] for a in appts))

        DashboardCard(
            self,
            "Today's Appointments",
            str(len(today_appts)),
            "📅",
            "#F59E0B",
            "Scheduled Today"
        ).grid(row=2, column=0, padx=15, pady=10, sticky="nsew")

        DashboardCard(
            self,
            "Total Treated Patients",
            str(unique_patients),
            "👤",
            "#2563EB",
            "Unique Patients"
        ).grid(row=2, column=1, padx=15, pady=10, sticky="nsew")

        details_frame = ctk.CTkFrame(self, fg_color="transparent")
        details_frame.grid(row=3, column=0, columnspan=2, padx=15, pady=15, sticky="nsew")
        details_frame.columnconfigure((0, 1), weight=1)

        today_container = ctk.CTkFrame(details_frame, corner_radius=12)
        today_container.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(today_container, text="📅 Today's Patients Schedule", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=15, pady=10)
        
        today_scroll = ctk.CTkScrollableFrame(today_container, height=250)
        today_scroll.pack(fill="both", expand=True, padx=10, pady=5)
        
        if today_appts:
            for a in today_appts:
                time_str = a[3].strftime("%I:%M %p") if hasattr(a[3], "strftime") else str(a[3])
                lbl = ctk.CTkLabel(today_scroll, text=f"⏰ {time_str} | Patient: {a[1]}", font=("Segoe UI", 12), anchor="w")
                lbl.pack(fill="x", padx=10, pady=5)
        else:
            lbl = ctk.CTkLabel(today_scroll, text="No appointments scheduled for today.", font=("Segoe UI", 11, "italic"), text_color="#6B7280")
            lbl.pack(pady=30)

        actions_container = ctk.CTkFrame(details_frame, corner_radius=12)
        actions_container.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(actions_container, text="⚡ Quick Shortcuts", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=15, pady=10)
        
        btn_appt = ctk.CTkButton(
            actions_container,
            text="📅 View My Appointments List",
            height=40,
            command=lambda: self.navigate_callback("Appointments") if self.navigate_callback else None
        )
        btn_appt.pack(fill="x", padx=20, pady=10)

        btn_patients = ctk.CTkButton(
            actions_container,
            text="👤 Search Patient Medical Records",
            height=40,
            command=lambda: self.navigate_callback("Patients") if self.navigate_callback else None
        )
        btn_patients.pack(fill="x", padx=20, pady=10)

    def build_reception_ui(self):
        from services.appointment_service import AppointmentService
        from services.billing_service import BillingService
        from components.dashboard_card import DashboardCard
        from database.repositories.appointment_repository import AppointmentRepository
        from tkinter import messagebox

        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_columnconfigure((3, 4), weight=0)

        # Greeting Receptionist by name
        reception_name = "Reception"

        title = ctk.CTkLabel(
            self,
            text="📋 Receptionist Dashboard",
            font=("Segoe UI", 28, "bold")
        )
        title.grid(row=0, column=0, columnspan=2, pady=(20, 10), sticky="w", padx=20)

        refresh_btn = ctk.CTkButton(
            self,
            text="🔄 Refresh",
            width=120,
            command=self.refresh_dashboard
        )
        refresh_btn.grid(row=0, column=2, padx=20, pady=(20, 10), sticky="e")

        self.last_refresh_label = ctk.CTkLabel(
            self,
            text="Last refreshed: --",
            font=("Segoe UI", 10),
            text_color="#6B7280"
        )
        self.last_refresh_label.grid(row=1, column=0, columnspan=2, sticky="w", padx=20, pady=(0, 15))
        self.update_refresh_time()

        success_appts, _, appts = AppointmentService.get_all_appointments(role="Super Admin")
        if not success_appts or not appts:
            appts = []

        pending_requests = [a for a in appts if a[4] == "Requested"]
        
        import datetime
        today_date = datetime.date.today()
        today_appts = []
        for a in appts:
            dt = None
            if hasattr(a[3], "date"):
                dt = a[3].date()
            elif isinstance(a[3], str):
                try:
                    dt = datetime.datetime.strptime(a[3].split()[0], "%Y-%m-%d").date()
                except Exception:
                    pass
            if dt == today_date and a[4] == "Scheduled":
                today_appts.append(a)

        success_unbilled, unbilled_rows = BillingService.get_appointments_for_billing()
        unbilled_count = len(unbilled_rows) if success_unbilled else 0

        DashboardCard(
            self,
            "Pending Requests",
            str(len(pending_requests)),
            "⏳",
            "#F59E0B",
            "Require Approval"
        ).grid(row=2, column=0, padx=15, pady=10, sticky="nsew")

        DashboardCard(
            self,
            "Today's Appointments",
            str(len(today_appts)),
            "📅",
            "#2563EB",
            "Scheduled Today"
        ).grid(row=2, column=1, padx=15, pady=10, sticky="nsew")

        DashboardCard(
            self,
            "Unbilled Completed",
            str(unbilled_count),
            "💰",
            "#EF4444",
            "Awaiting Billing"
        ).grid(row=2, column=2, padx=15, pady=10, sticky="nsew")

        details_frame = ctk.CTkFrame(self, fg_color="transparent")
        details_frame.grid(row=3, column=0, columnspan=3, padx=15, pady=15, sticky="nsew")
        details_frame.columnconfigure((0, 1), weight=1)

        reqs_container = ctk.CTkFrame(details_frame, corner_radius=12)
        reqs_container.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(reqs_container, text="⏳ Pending Requests Approval Queue", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=15, pady=10)
        
        reqs_scroll = ctk.CTkScrollableFrame(reqs_container, height=300)
        reqs_scroll.pack(fill="both", expand=True, padx=10, pady=5)

        def approve_appt(appt_id, appt_date):
            try:
                AppointmentRepository.update_appointment(appt_id, appt_date, "Scheduled")
                messagebox.showinfo("Approved", f"Appointment #{appt_id} approved successfully.")
                self.refresh_dashboard()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to approve: {str(e)}")

        def reject_appt(appt_id):
            try:
                AppointmentRepository.cancel_appointment(appt_id)
                messagebox.showinfo("Rejected", f"Appointment #{appt_id} cancelled.")
                self.refresh_dashboard()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to reject: {str(e)}")

        if pending_requests:
            for a in pending_requests:
                row_frame = ctk.CTkFrame(reqs_scroll, fg_color="transparent")
                row_frame.pack(fill="x", padx=10, pady=5)
                
                time_str = a[3].strftime("%d-%b %I:%M %p") if hasattr(a[3], "strftime") else str(a[3])
                details_lbl = ctk.CTkLabel(row_frame, text=f"#{a[0]} | Patient: {a[1]}\nDoctor: {a[2]} | {time_str}", font=("Segoe UI", 11), justify="left", anchor="w")
                details_lbl.pack(side="left", fill="x", expand=True)

                reject_btn = ctk.CTkButton(
                    row_frame,
                    text="✖",
                    width=30,
                    height=30,
                    fg_color="#EF4444",
                    hover_color="#DC2626",
                    command=lambda aid=a[0]: reject_appt(aid)
                )
                reject_btn.pack(side="right", padx=5)

                approve_btn = ctk.CTkButton(
                    row_frame,
                    text="✔",
                    width=30,
                    height=30,
                    fg_color="#10B981",
                    hover_color="#059669",
                    command=lambda aid=a[0], adt=a[3]: approve_appt(aid, adt)
                )
                approve_btn.pack(side="right", padx=5)
        else:
            lbl = ctk.CTkLabel(reqs_scroll, text="No pending appointment requests.", font=("Segoe UI", 11, "italic"), text_color="#6B7280")
            lbl.pack(pady=40)

        today_container = ctk.CTkFrame(details_frame, corner_radius=12)
        today_container.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(today_container, text="📅 Today's Schedule Queue", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=15, pady=10)
        
        today_scroll = ctk.CTkScrollableFrame(today_container, height=300)
        today_scroll.pack(fill="both", expand=True, padx=10, pady=5)
        
        if today_appts:
            for a in today_appts:
                time_str = a[3].strftime("%I:%M %p") if hasattr(a[3], "strftime") else str(a[3])
                lbl_text = f"⏰ {time_str} | Patient: {a[1]}\nDoctor: {a[2]}"
                lbl = ctk.CTkLabel(today_scroll, text=lbl_text, font=("Segoe UI", 12), anchor="w", justify="left")
                lbl.pack(fill="x", padx=10, pady=5)
        else:
            lbl = ctk.CTkLabel(today_scroll, text="No appointments scheduled for today.", font=("Segoe UI", 11, "italic"), text_color="#6B7280")
            lbl.pack(pady=40)

        quick_actions_frame = ctk.CTkFrame(self, corner_radius=12)
        quick_actions_frame.grid(row=4, column=0, columnspan=3, padx=15, pady=15, sticky="ew")
        ctk.CTkLabel(quick_actions_frame, text="⚡ Quick Actions", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=15, pady=10)
        
        actions_subframe = ctk.CTkFrame(quick_actions_frame, fg_color="transparent")
        actions_subframe.pack(fill="x", padx=10, pady=(0, 10))
        
        btn_appt = ctk.CTkButton(
            actions_subframe,
            text="📅 Book New Appointment",
            command=lambda: self.navigate_callback("Appointments") if self.navigate_callback else None
        )
        btn_appt.pack(side="left", padx=10, pady=5, expand=True, fill="x")
        
        btn_patients = ctk.CTkButton(
            actions_subframe,
            text="👤 Register/Manage Patients",
            command=lambda: self.navigate_callback("Patients") if self.navigate_callback else None
        )
        btn_patients.pack(side="left", padx=10, pady=5, expand=True, fill="x")

        