from database.repositories.patient_repository import (
    PatientRepository
)

patients = (
    PatientRepository
    .get_all_patients()
)

for patient in patients:

    print(patient)