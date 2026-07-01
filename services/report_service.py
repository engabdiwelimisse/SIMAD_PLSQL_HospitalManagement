import csv
import oracledb

from database.repositories.report_repository import ReportRepository


class ReportService:
    """Service layer for Reports & Analytics module."""

    @staticmethod
    def get_patient_report(start_date=None, end_date=None):
        """Get patient report with optional date filters."""
        try:
            data = ReportRepository.get_patient_report(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching patient report: {e}")
        except Exception as e:
            return (False, f"Error fetching patient report: {e}")

    @staticmethod
    def get_doctor_report(department=None):
        """Get doctor report with optional department filter."""
        try:
            data = ReportRepository.get_doctor_report(department)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching doctor report: {e}")
        except Exception as e:
            return (False, f"Error fetching doctor report: {e}")

    @staticmethod
    def get_appointment_report(start_date=None, end_date=None, department=None):
        """Get appointment report with optional date and department filters."""
        try:
            data = ReportRepository.get_appointment_report(start_date, end_date, department)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching appointment report: {e}")
        except Exception as e:
            return (False, f"Error fetching appointment report: {e}")

    @staticmethod
    def get_billing_report(start_date=None, end_date=None):
        """Get billing report with optional date filters."""
        try:
            data = ReportRepository.get_billing_report(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching billing report: {e}")
        except Exception as e:
            return (False, f"Error fetching billing report: {e}")

    @staticmethod
    def get_revenue_report(start_date=None, end_date=None):
        """Get revenue report with optional date filters."""
        try:
            data = ReportRepository.get_revenue_report(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching revenue report: {e}")
        except Exception as e:
            return (False, f"Error fetching revenue report: {e}")

    @staticmethod
    def get_departments():
        """Get list of all departments."""
        try:
            data = ReportRepository.get_departments()
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching departments: {e}")
        except Exception as e:
            return (False, f"Error fetching departments: {e}")

    @staticmethod
    def get_overview_stats(start_date=None, end_date=None):
        """Get overview statistics with optional date filters."""
        try:
            data = ReportRepository.get_overview_stats(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching overview stats: {e}")
        except Exception as e:
            return (False, f"Error fetching overview stats: {e}")

    @staticmethod
    def get_revenue_by_department(start_date=None, end_date=None):
        """Get revenue breakdown by department with optional date filters."""
        try:
            data = ReportRepository.get_revenue_by_department(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching revenue by department: {e}")
        except Exception as e:
            return (False, f"Error fetching revenue by department: {e}")

    @staticmethod
    def get_appointments_by_status(start_date=None, end_date=None):
        """Get appointment counts grouped by status with optional date filters."""
        try:
            data = ReportRepository.get_appointments_by_status(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching appointments by status: {e}")
        except Exception as e:
            return (False, f"Error fetching appointments by status: {e}")

    @staticmethod
    def get_revenue_trend(start_date=None, end_date=None):
        """Get revenue trend over time with optional date filters."""
        try:
            data = ReportRepository.get_revenue_trend(start_date, end_date)
            return (True, data)
        except oracledb.Error as e:
            return (False, f"Database error while fetching revenue trend: {e}")
        except Exception as e:
            return (False, f"Error fetching revenue trend: {e}")

    @staticmethod
    def export_csv(filename, headers, rows):
        """Export data to a CSV file with UTF-8 BOM encoding for Excel compatibility."""
        try:
            with open(filename, mode='w', newline='', encoding='utf-8-sig') as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(headers)
                writer.writerows(rows)
            return (True, f"CSV exported successfully to {filename}")
        except Exception as e:
            return (False, f"Error exporting CSV: {e}")

    @staticmethod
    def get_role_access(role):
        """Return a dictionary mapping tab names to boolean access flags based on user role."""
        role_permissions = {
            "Administrator": {
                "Overview": True,
                "Patients": True,
                "Doctors": True,
                "Appointments": True,
                "Billing": True,
            },
            "Billing Officer": {
                "Overview": True,
                "Patients": False,
                "Doctors": False,
                "Appointments": False,
                "Billing": True,
            },
            "Receptionist": {
                "Overview": True,
                "Patients": True,
                "Doctors": True,
                "Appointments": True,
                "Billing": False,
            },
            "Doctor": {
                "Overview": True,
                "Patients": True,
                "Doctors": True,
                "Appointments": True,
                "Billing": False,
            },
        }

        return role_permissions.get(role, {
            "Overview": False,
            "Patients": False,
            "Doctors": False,
            "Appointments": False,
            "Billing": False,
        })
