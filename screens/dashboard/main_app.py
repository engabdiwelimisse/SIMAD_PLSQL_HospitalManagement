import customtkinter as ctk

from components.sidebar import Sidebar
from components.topbar import TopBar

from screens.dashboard.dashboard_screen import DashboardScreen
from screens.patients.patient_screen import PatientScreen
from screens.doctors.doctor_screen import DoctorScreen
from screens.appointments.appointment_management import AppointmentManagement
from screens.billing.billing_management import BillingManagement
from screens.reports.reports_screen import ReportsScreen

from utils.session_manager import SessionManager


class MainApp(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.parent = parent

        self.pack(
            fill="both",
            expand=True
        )

        self.build_ui()

    def build_ui(self):

        self.sidebar = Sidebar(
            self,
            self.navigate
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        right_frame = ctk.CTkFrame(self)

        right_frame.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.topbar = TopBar(right_frame)

        self.topbar.pack(
            fill="x"
        )

        self.content_frame = ctk.CTkFrame(
            right_frame
        )

        self.content_frame.pack(
            fill="both",
            expand=True
        )

        self.navigate("Dashboard")

    def clear_content(self):

        for widget in self.content_frame.winfo_children():

            widget.destroy()

    def navigate(self, screen_name):

        self.clear_content()

        if screen_name == "Dashboard":

            screen = DashboardScreen(
                self.content_frame,
                navigate_callback=self.navigate
            )

        elif screen_name in ["Patients", "My Profile"]:
            screen = PatientScreen(
                self.content_frame
            )
        elif screen_name in ["Doctors", "Available Doctors"]:
            screen = DoctorScreen(
                self.content_frame
            )

        elif screen_name == "Appointments":

            screen = AppointmentManagement(
                self.content_frame
            )

        elif screen_name == "Billing":

            screen = BillingManagement(
                self.content_frame
            )

        elif screen_name == "Reports":

            screen = ReportsScreen(
                self.content_frame
            )

        elif screen_name == "Logout":
            SessionManager.clear_session()
            self.destroy()
            from screens.login.login_screen import LoginScreen
            LoginScreen(self.parent)
            return

        screen.pack(
            fill="both",
            expand=True
        )