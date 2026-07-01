from database.repositories.billing_repository import BillingRepository
import oracledb

class BillingService:
    @staticmethod
    def get_all_bills(search_text=None):
        """Retrieve all bills, optionally filtering by search text."""
        try:
            bills = BillingRepository.get_all_bills()
            
            if search_text:
                search_text = search_text.lower()
                filtered_bills = []
                for row in bills:
                    # Search by Bill ID, Patient Name, or Status
                    if (search_text in str(row[0]).lower() or 
                        search_text in str(row[2]).lower() or 
                        search_text in str(row[6]).lower()):
                        filtered_bills.append(row)
                return True, filtered_bills
                
            return True, bills
        except oracledb.Error as e:
            return False, f"Database Error: {str(e)}"
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def get_payment_history(search_text=None):
        """Retrieve payment history, optionally filtering by search text."""
        try:
            payments = BillingRepository.get_payment_history()
            
            if search_text:
                search_text = search_text.lower()
                filtered_payments = []
                for row in payments:
                    # Search by Payment ID, Bill ID, Patient Name, Method
                    if (search_text in str(row[0]).lower() or 
                        search_text in str(row[1]).lower() or 
                        search_text in str(row[2]).lower() or
                        search_text in str(row[4]).lower()):
                        filtered_payments.append(row)
                return True, filtered_payments
                
            return True, payments
        except oracledb.Error as e:
            return False, f"Database Error: {str(e)}"
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def get_appointments_for_billing():
        """Retrieve completed appointments ready for billing."""
        try:
            return True, BillingRepository.get_appointments_for_billing()
        except oracledb.Error as e:
            return False, f"Database Error: {str(e)}"
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def generate_bill(appointment_id):
        """Generate a new bill for an appointment."""
        if not appointment_id:
            return False, "Please select an appointment."
            
        try:
            # Prevent duplicate bill generation for the same appointment
            if BillingRepository.check_bill_exists_for_appointment(appointment_id):
                return False, "A bill has already been generated for this appointment."
                
            amount = BillingRepository.generate_bill(appointment_id)
            return True, f"Bill generated successfully. Amount: ${amount:,.2f}"
        except oracledb.Error as e:
            # Map specific Oracle errors if necessary
            err_msg = str(e)
            if "ORA-20000" in err_msg:
                return False, "Validation Error: Invalid appointment data."
            return False, f"Database Error: {err_msg}"
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def process_payment(bill_id, amount_paid, method, current_status, current_balance):
        """Process a payment against a bill."""
        if not bill_id:
            return False, "Please select a bill."
            
        if not amount_paid:
            return False, "Please enter a payment amount."
            
        try:
            amount_paid = float(amount_paid)
            if amount_paid <= 0:
                return False, "Payment amount must be greater than zero."
        except ValueError:
            return False, "Invalid payment amount format."
            
        if method == "Select Payment Method":
            return False, "Please select a valid payment method."

        # Prevent payments against Cancelled or fully Paid bills
        if current_status == "Cancelled":
            return False, "Cannot process payment. This bill has been cancelled."
            
        if current_status == "Paid":
            return False, "Cannot process payment. This bill is already fully paid."

        # Prevent overpayments
        if amount_paid > current_balance:
            return False, f"Payment amount (${amount_paid:,.2f}) cannot exceed the outstanding balance (${current_balance:,.2f})."

        try:
            # Process payment using stored procedure
            # The procedure handles the insert and the status update
            BillingRepository.process_payment(bill_id, amount_paid, method)
            
            # Re-calculate balance to confirm
            new_balance = BillingRepository.calculate_balance(bill_id)
            status_msg = "fully paid" if new_balance == 0 else "partially paid"
            
            return True, f"Payment of ${amount_paid:,.2f} processed successfully. Bill is now {status_msg}."
        except oracledb.Error as e:
            return False, f"Database Error: {str(e)}"
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def cancel_bill(bill_id, current_paid_amount):
        """Cancel a bill. Only allowed if no payments have been made."""
        if not bill_id:
            return False, "Please select a bill to cancel."
            
        if current_paid_amount > 0:
            return False, "Cannot cancel a bill that has existing payments. Process a refund first."
            
        try:
            BillingRepository.update_bill_status(bill_id, "Cancelled")
            return True, "Bill has been cancelled successfully."
        except oracledb.Error as e:
            return False, f"Database Error: {str(e)}"
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def get_patient_bills(patient_id):
        try:
            return True, BillingRepository.get_patient_bills(patient_id)
        except oracledb.Error as e:
            return False, f"Database Error: {str(e)}"
        except Exception as e:
            return False, f"System Error: {str(e)}"
