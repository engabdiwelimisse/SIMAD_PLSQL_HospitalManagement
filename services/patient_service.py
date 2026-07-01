import re

from database.repositories.patient_repository import (
    PatientRepository
)


class PatientService:

    @staticmethod
    def get_all_patients():

        return (
            PatientRepository
            .get_all_patients()
        )

    @staticmethod
    def search_patients(search_text):

        return (
            PatientRepository
            .search_patients(search_text)
        )

    @staticmethod
    def add_patient(
        full_name,
        gender,
        date_of_birth,
        email,
        phone,
        address
    ):

        # Full Name Validation

        if not full_name.strip():

            raise ValueError(
                "Full Name is required."
            )

        if len(full_name.strip()) < 3:

            raise ValueError(
                "Full Name must contain at least 3 characters."
            )

        # Gender Validation

        if gender not in [
            "Male",
            "Female"
        ]:

            raise ValueError(
                "Invalid gender."
            )

        # Phone Validation

        phone = phone.strip()

        if not phone:

            raise ValueError(
                "Phone is required."
            )

        if not re.fullmatch(r"\d{8,}", phone):

            raise ValueError(
                "Phone number must contain only digits and be at least 8 characters long."
            )

        # Email Validation

        if not email.strip():

            raise ValueError(
                "Email is required."
            )

        if "@" not in email:

            raise ValueError(
                "Invalid email format."
            )

        return (
            PatientRepository
            .add_patient(
                full_name,
                gender,
                date_of_birth,
                email,
                phone,
                address
            )
        )

    @staticmethod
    def update_patient(
        patient_id,
        full_name,
        gender,
        date_of_birth,
        email,
        phone,
        address
    ):

        # Full Name Validation

        if not full_name.strip():

            raise ValueError(
                "Full Name is required."
            )

        if len(full_name.strip()) < 3:

            raise ValueError(
                "Full Name must contain at least 3 characters."
            )

        # Gender Validation

        if gender not in [
            "Male",
            "Female"
        ]:

            raise ValueError(
                "Invalid gender."
            )

        # Phone Validation

        phone = phone.strip()

        if not phone:

            raise ValueError(
                "Phone is required."
            )

        if not re.fullmatch(r"\d{8,}", phone):

            raise ValueError(
                "Phone number must contain only digits and be at least 8 characters long."
            )

        # Email Validation

        if not email.strip():

            raise ValueError(
                "Email is required."
            )

        if "@" not in email:

            raise ValueError(
                "Invalid email format."
            )

        return (
            PatientRepository
            .update_patient(
                patient_id,
                full_name,
                gender,
                date_of_birth,
                email,
                phone,
                address
            )
        )

    @staticmethod
    def delete_patient(patient_id):

        return (
            PatientRepository
            .delete_patient(patient_id)
        )

    @staticmethod
    def get_patient_by_id(patient_id):
        return PatientRepository.get_patient_by_id(patient_id)