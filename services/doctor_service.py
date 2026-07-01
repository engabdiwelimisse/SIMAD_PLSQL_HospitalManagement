from database.repositories.doctor_repository import (
    DoctorRepository
)


class DoctorService:

    @staticmethod
    def get_all_doctors():

        return (
            DoctorRepository
            .get_all_doctors()
        )

    @staticmethod
    def search_doctors(search_text=None, department_id=None, specialization_id=None):

        return (
            DoctorRepository
            .search_doctors(search_text, department_id, specialization_id)
        )

    @staticmethod
    def get_departments():

        return (
            DoctorRepository
            .get_departments()
        )

    @staticmethod
    def get_specializations():

        return (
            DoctorRepository
            .get_specializations()
        )

    @staticmethod
    def validate_doctor(
        full_name,
        gender,
        phone,
        email
    ):

        if not full_name.strip():

            raise ValueError(
                "Doctor Name is required."
            )

        if len(full_name.strip()) < 3:

            raise ValueError(
                "Doctor Name must contain at least 3 characters."
            )

        if gender not in [
            "Male",
            "Female"
        ]:

            raise ValueError(
                "Invalid Gender."
            )

        if not phone.strip():

            raise ValueError(
                "Phone is required."
            )

        if len(phone.strip()) < 8:

            raise ValueError(
                "Invalid phone number."
            )

        if not email.strip():

            raise ValueError(
                "Email is required."
            )

        if "@" not in email:

            raise ValueError(
                "Invalid email format."
            )

    @staticmethod
    def add_doctor(
        full_name,
        gender,
        phone,
        email,
        department_id,
        specialization_id
    ):

        DoctorService.validate_doctor(
            full_name,
            gender,
            phone,
            email
        )

        DoctorRepository.add_doctor(
            full_name,
            gender,
            phone,
            email,
            department_id,
            specialization_id
        )

    @staticmethod
    def update_doctor(
        doctor_id,
        full_name,
        gender,
        phone,
        email,
        department_id,
        specialization_id
    ):

        DoctorService.validate_doctor(
            full_name,
            gender,
            phone,
            email
        )

        DoctorRepository.update_doctor(
            doctor_id,
            full_name,
            gender,
            phone,
            email,
            department_id,
            specialization_id
        )

    @staticmethod
    def delete_doctor(
        doctor_id
    ):

        DoctorRepository.delete_doctor(
            doctor_id
        )

    @staticmethod
    def get_doctor_by_id(doctor_id):
        return DoctorRepository.get_doctor_by_id(doctor_id)
