from datetime import datetime

from services.patient_service import (
    PatientService
)


PatientService.add_patient(
    "Service Test",
    "Male",
    datetime(
        2000,
        1,
        1
    ),
    "service@test.com",
    "0617777777",
    "Mogadishu"
)

print(
    "Patient Added Successfully"
)