# High Professional Validation: Dynamic Time Slots

The user wants "high professional validation" to prevent double booking. While the database securely blocks double booking, the UI currently allows the user to select *any* time slot and simply throws an error if it's taken.

To provide a high professional experience, we will dynamically filter the Time Dropdown so that it only displays time slots that are actively available for the selected Doctor on the selected Date.

## Proposed Changes

### 1. `database/repositories/appointment_repository.py`
Add a method `get_booked_times(doctor_id, date_str)`:
- Queries the `appointments` table for a specific `doctor_id` and `appointment_date`.
- Returns a list of times (e.g. `['09:00', '10:30']`) that are already booked and not cancelled.

### 2. `services/appointment_service.py`
Add a method `get_available_times(doctor_id, date_str)`:
- Fetches all booked times from the repository.
- Takes the standard master list of all time slots (09:00 to 18:00).
- Removes the booked times from the master list and returns the available times.

### 3. `screens/appointments/appointment_management.py`
- Bind the Doctor Dropdown (`command=self.update_time_slots`) and the Date Picker (`bind("<<DateEntrySelected>>", self.update_time_slots)`) to a new UI method.
- Create `update_time_slots()` to fetch the dynamic available times from the Service Layer and update `self.time_combo.configure(values=new_values)`.
- If no slots are available, it will show `["Fully Booked"]` and disable the Create button.

## Verification
- Select a doctor and a date that has an appointment. The time combo should shrink and exclude the booked time.
- Change the doctor or date, and the combo box should instantly refresh.
