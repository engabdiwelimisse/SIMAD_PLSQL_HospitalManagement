from database.repositories.dashboard_repository import (
    DashboardRepository
)

from database.repositories.dashboard_analytics_repository import (
    DashboardAnalyticsRepository
)


class DashboardService:

    @staticmethod
    def get_dashboard_stats():

        patients = DashboardRepository.get_total_patients()
        doctors = DashboardRepository.get_total_doctors()
        appointments = DashboardRepository.get_total_appointments()
        bills = DashboardRepository.get_total_bills()
        revenue = DashboardRepository.get_today_revenue()

        total = (
            patients +
            doctors +
            appointments +
            bills
        )

        if total == 0:
            total = 1

        return {

            "patients": patients,
            "doctors": doctors,
            "appointments": appointments,
            "bills": bills,
            "revenue": revenue,

            "patients_pct":
                f"{(patients/total)*100:.1f}%",

            "doctors_pct":
                f"{(doctors/total)*100:.1f}%",

            "appointments_pct":
                f"{(appointments/total)*100:.1f}%",

            "bills_pct":
                f"{(bills/total)*100:.1f}%"
        }

    @staticmethod
    def get_appointment_status():

        return (
            DashboardAnalyticsRepository
            .get_appointment_status_data()
        )

    @staticmethod
    def get_revenue_trend():

        return (
            DashboardAnalyticsRepository
            .get_revenue_trend()
        )

    @staticmethod
    def get_recent_patients():

        return (
            DashboardAnalyticsRepository
            .get_recent_patients()
        )

    @staticmethod
    def get_recent_appointments():

        return (
            DashboardAnalyticsRepository
            .get_recent_appointments()
        )
    