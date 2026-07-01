from services.doctor_service import (
    DoctorService
)


doctors = (
    DoctorService
    .get_all_doctors()
)

print(
    f"Doctors Loaded: {len(doctors)}"
)
