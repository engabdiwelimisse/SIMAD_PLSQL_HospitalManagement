from datetime import date

from database.repositories.patient_repository import (
    PatientRepository
)

result = PatientRepository.add_patient(
    "Repository Test",
    "Male",
    date(2000, 1, 1),
    "repository@test.com",
    "0619999999",
    "Test Address"
)

print(result)