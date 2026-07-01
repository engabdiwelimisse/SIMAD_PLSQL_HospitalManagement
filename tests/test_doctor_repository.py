from database.repositories.doctor_repository import (
    DoctorRepository
)


doctors = (
    DoctorRepository
    .get_all_doctors()
)

for doctor in doctors:

    print(doctor)
