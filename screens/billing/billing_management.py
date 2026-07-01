import customtkinter as ctk
from tkinter import messagebox

from components.billing_table import BillingTable
from components.payment_history_table import PaymentHistoryTable
from services.billing_service import BillingService
from utils.session_manager import SessionManager

class BillingManagement(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.selected_bill_id = None
        self.current_balance = 0.0
        self.current_status = ""
        
        self.role = SessionManager.current_role
        self.build_ui()
        self.apply_role_restrictions()
        self.refresh_data()

    def build_ui(self):
        self.pack_propagate(False)

        # Title
        title_label = ctk.CTkLabel(
            self,
            text="💳 Billing Management",
            font=("Segoe UI", 20, "bold")
        )
        title_label.pack(padx=20, pady=(15, 10), anchor="w")

        # 1. Statistics Cards
        self.build_stats_cards()

        # 2. Search Section
        self.build_search_section()

        # 3. Form Section
        self.build_form()

        # 4. Tables Section (Tabview for Bills and Payment History)
        self.build_tables()

    def build_stats_cards(self):
        stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        stats_frame.pack(fill="x", padx=20, pady=(0, 10))

        # 6 cards in a single row
        card_titles = [
            "Total Bills", "Pending Bills", "Paid Bills", 
            "Revenue Today", "Outstanding Balance", "Total Payments"
        ]
        
        self.stat_labels = {}
        for title in card_titles:
            card = ctk.CTkFrame(stats_frame, fg_color="#F8FAFC", corner_radius=8, border_width=1, border_color="#E2E8F0")
            card.pack(side="left", fill="both", expand=True, padx=5)
            
            ctk.CTkLabel(card, text=title, font=("Segoe UI", 11), text_color="#64748B").pack(pady=(10, 0))
            value_label = ctk.CTkLabel(card, text="0", font=("Segoe UI", 16, "bold"), text_color="#0F172A")
            value_label.pack(pady=(0, 10))
            self.stat_labels[title] = value_label

    def build_search_section(self):
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.pack(fill="x", padx=20, pady=(0, 10))

        self.search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search Bills by Patient Name, Bill ID, or Status...")
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_entry.bind("<Return>", lambda e: self.search_data())

        search_btn = ctk.CTkButton(search_frame, text="🔍 Search", width=100, command=self.search_data)
        search_btn.pack(side="left")
        
        refresh_btn = ctk.CTkButton(search_frame, text="🔄 Refresh", width=100, fg_color="#475569", hover_color="#334155", command=self.refresh_data)
        refresh_btn.pack(side="left", padx=(10, 0))

    def build_form(self):
        form_frame = ctk.CTkFrame(self, fg_color="#F8FAFC", corner_radius=8, border_width=1, border_color="#E2E8F0")
        form_frame.pack(fill="x", padx=20, pady=10)

        # Row 1: Patient Selection & Bill Amount
        ctk.CTkLabel(form_frame, text="Patient / Appointment", font=("Segoe UI", 12)).grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")
        self.patient_combo = ctk.CTkComboBox(form_frame, width=250, values=["Select Appointment..."])
        self.patient_combo.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")

        ctk.CTkLabel(form_frame, text="Bill Amount / Balance", font=("Segoe UI", 12)).grid(row=0, column=1, padx=10, pady=(10, 0), sticky="w")
        self.amount_entry = ctk.CTkEntry(form_frame, width=150, placeholder_text="$0.00", state="disabled")
        self.amount_entry.grid(row=1, column=1, padx=10, pady=(0, 10), sticky="w")

        # Row 2: Status & Payment Method
        ctk.CTkLabel(form_frame, text="Bill Status", font=("Segoe UI", 12)).grid(row=2, column=0, padx=10, pady=0, sticky="w")
        self.status_entry = ctk.CTkEntry(form_frame, width=250, placeholder_text="Pending", state="disabled")
        self.status_entry.grid(row=3, column=0, padx=10, pady=(0, 10), sticky="w")

        ctk.CTkLabel(form_frame, text="Payment Method", font=("Segoe UI", 12)).grid(row=2, column=1, padx=10, pady=0, sticky="w")
        methods = ["Select Payment Method", "Cash", "EVC Plus", "Premier Wallet", "Zaad", "Bank Transfer"]
        self.method_combo = ctk.CTkComboBox(form_frame, width=150, values=methods)
        self.method_combo.grid(row=3, column=1, padx=10, pady=(0, 10), sticky="w")

        # Payment Amount Input (New row for payment)
        ctk.CTkLabel(form_frame, text="Payment Amount", font=("Segoe UI", 12)).grid(row=2, column=2, padx=10, pady=0, sticky="w")
        self.payment_entry = ctk.CTkEntry(form_frame, width=150, placeholder_text="Enter Amount...")
        self.payment_entry.grid(row=3, column=2, padx=10, pady=(0, 10), sticky="w")

        # Action Buttons
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.grid(row=1, column=3, rowspan=3, padx=20, pady=10, sticky="e")

        self.generate_btn = ctk.CTkButton(btn_frame, text="➕ Generate Bill", fg_color="#0284C7", hover_color="#0369A1", command=self.on_generate_bill)
        self.generate_btn.pack(fill="x", pady=2)

        self.pay_btn = ctk.CTkButton(btn_frame, text="💰 Process Payment", fg_color="#16A34A", hover_color="#15803D", command=self.on_process_payment)
        self.pay_btn.pack(fill="x", pady=2)

        self.receipt_btn = ctk.CTkButton(btn_frame, text="🧾 Generate Receipt", fg_color="#4F46E5", hover_color="#4338CA", command=self.on_generate_receipt)
        self.receipt_btn.pack(fill="x", pady=2)

        self.cancel_btn = ctk.CTkButton(btn_frame, text="❌ Cancel Bill", fg_color="#DC2626", hover_color="#B91C1C", command=self.on_cancel_bill)
        self.cancel_btn.pack(fill="x", pady=2)

        self.clear_btn = ctk.CTkButton(btn_frame, text="🧹 Clear", fg_color="#94A3B8", hover_color="#64748B", command=self.clear_form)
        self.clear_btn.pack(fill="x", pady=2)
        
        form_frame.grid_columnconfigure(3, weight=1)

    def build_tables(self):
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.tabview.add("Billing Records")
        self.tabview.add("Payment History")

        self.billing_table = BillingTable(self.tabview.tab("Billing Records"), select_callback=self.on_bill_selected)
        self.billing_table.pack(fill="both", expand=True)

        self.payment_table = PaymentHistoryTable(self.tabview.tab("Payment History"))
        self.payment_table.pack(fill="both", expand=True)

    def apply_role_restrictions(self):
        if self.role == "Receptionist":
            self.generate_btn.configure(state="disabled")
            self.pay_btn.configure(state="disabled")
            self.cancel_btn.configure(state="disabled")
            self.method_combo.configure(state="disabled")
            self.payment_entry.configure(state="disabled")
        elif self.role == "Doctor":
            # Doctors shouldn't handle billing. Disable all interactive elements recursively.
            def disable_recursive(widget):
                try:
                    widget.configure(state="disabled")
                except Exception:
                    pass
                for child in widget.winfo_children():
                    disable_recursive(child)
            disable_recursive(self)

    def search_data(self):
        search_text = self.search_entry.get().strip()
        
        # Search Bills
        success_bills, bills = BillingService.get_all_bills(search_text)
        if success_bills:
            self.billing_table.populate(bills)
        
        # Search Payments
        success_payments, payments = BillingService.get_payment_history(search_text)
        if success_payments:
            self.payment_table.populate(payments)

    def refresh_data(self):
        self.search_entry.delete(0, 'end')
        
        # Refresh Tables
        success_bills, bills = BillingService.get_all_bills()
        if success_bills:
            self.billing_table.populate(bills)
            
        success_payments, payments = BillingService.get_payment_history()
        if success_payments:
            self.payment_table.populate(payments)
            
        # Refresh Appointments Combobox
        success_appts, appts = BillingService.get_appointments_for_billing()
        if success_appts:
            combo_values = ["Select Appointment..."]
            for a in appts:
                # Format: "ApptID - PatientName (Date)"
                date_str = a[2].strftime("%Y-%m-%d") if hasattr(a[2], 'strftime') else str(a[2])
                combo_values.append(f"{a[0]} - {a[1]} ({date_str})")
            
            # Keep current selection if possible
            current_val = self.patient_combo.get()
            self.patient_combo.configure(values=combo_values)
            if current_val in combo_values:
                self.patient_combo.set(current_val)
            else:
                self.patient_combo.set("Select Appointment...")
        
        # Update Statistics Cards
        try:
            if success_bills and success_payments:
                total_bills = len(bills)
                pending_bills = sum(1 for b in bills if b[6] == 'Pending')
                paid_bills = sum(1 for b in bills if b[6] == 'Paid')
                # Outstanding = only unpaid balances (exclude Cancelled)
                outstanding_balance = sum(
                    float(b[8]) for b in bills if b[6] not in ('Cancelled',)
                )
                total_payments = sum(float(p[3]) for p in payments)

                from datetime import date
                today_str = date.today().strftime("%Y-%m-%d")
                revenue_today = 0
                for p in payments:
                    p_date = p[5].strftime("%Y-%m-%d") if hasattr(p[5], 'strftime') else str(p[5])
                    if today_str in p_date:
                        revenue_today += float(p[3])

                self.stat_labels["Total Bills"].configure(text=str(total_bills))
                self.stat_labels["Pending Bills"].configure(text=str(pending_bills))
                self.stat_labels["Paid Bills"].configure(text=str(paid_bills))
                self.stat_labels["Outstanding Balance"].configure(text=f"${outstanding_balance:,.2f}")
                self.stat_labels["Total Payments"].configure(text=f"${total_payments:,.2f}")
                self.stat_labels["Revenue Today"].configure(text=f"${revenue_today:,.2f}")
        except Exception:
            pass

    def on_bill_selected(self, values):
        self.clear_form()
        # Table columns order: Bill ID, Patient ID, Patient Name, Total Amount, Paid Amount, Balance, Status, Bill Date
        # Indexes:               0        1           2              3             4            5        6       7
        try:
            self.selected_bill_id = int(values[0])
            patient_name = str(values[2])
            total_amount_str = str(values[3])   # e.g. "$100.00"
            paid_amount_str = str(values[4])    # e.g. "$50.00"
            balance_str = str(values[5])        # e.g. "$50.00"
            display_status = str(values[6])     # e.g. "🟡 Pending"

            # Strip emoji from status for logic use
            if " " in display_status:
                status_text = display_status.split(" ", 1)[1]
            else:
                status_text = display_status

            self.current_status = status_text

            # Parse balance as float for payment validation
            clean_balance = balance_str.replace('$', '').replace(',', '').strip()
            self.current_balance = float(clean_balance) if clean_balance else 0.0

            # Fill form fields
            self.amount_entry.configure(state="normal")
            self.amount_entry.delete(0, 'end')
            self.amount_entry.insert(0, balance_str)  # Show current balance
            self.amount_entry.configure(state="disabled")

            self.status_entry.configure(state="normal")
            self.status_entry.delete(0, 'end')
            self.status_entry.insert(0, status_text)
            self.status_entry.configure(state="disabled")

            # Lock patient combo and show bill info
            self.patient_combo.set(f"Bill #{self.selected_bill_id} — {patient_name}")
            self.patient_combo.configure(state="disabled")

        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror("Selection Error", f"Could not load bill details: {e}")

    def clear_form(self):
        self.selected_bill_id = None
        self.current_balance = 0.0
        self.current_status = ""
        self.amount_entry.configure(state="normal")
        self.amount_entry.delete(0, 'end')
        self.amount_entry.configure(state="disabled")
        self.status_entry.configure(state="normal")
        self.status_entry.delete(0, 'end')
        self.status_entry.configure(state="disabled")
        self.payment_entry.delete(0, 'end')
        self.method_combo.set("Select Payment Method")
        
        if self.role != "Receptionist":
            self.patient_combo.configure(state="normal")
            self.patient_combo.set("Select Appointment...")
            
            # Repopulate combo with unbilled appointments
            success_appts, appts = BillingService.get_appointments_for_billing()
            if success_appts:
                combo_values = ["Select Appointment..."]
                for a in appts:
                    date_str = a[2].strftime("%Y-%m-%d") if hasattr(a[2], 'strftime') else str(a[2])
                    combo_values.append(f"{a[0]} - {a[1]} ({date_str})")
                self.patient_combo.configure(values=combo_values)

    def on_generate_bill(self):
        val = self.patient_combo.get()
        if val == "Select Appointment..." or not val:
            messagebox.showwarning("Warning", "Please select an appointment first.")
            return
            
        try:
            appointment_id = int(val.split(" - ")[0])
            success, msg = BillingService.generate_bill(appointment_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.clear_form()
                self.refresh_data()
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", "Invalid appointment selected.")

    def on_process_payment(self):
        if not self.selected_bill_id:
            messagebox.showwarning("Warning", "Please select a bill from the table first.")
            return
            
        amount_paid = self.payment_entry.get().strip()
        method = self.method_combo.get()
        
        success, msg = BillingService.process_payment(
            self.selected_bill_id, 
            amount_paid, 
            method, 
            self.current_status, 
            self.current_balance
        )
        
        if success:
            messagebox.showinfo("Success", msg)
            self.clear_form()
            self.refresh_data()
        else:
            messagebox.showerror("Error", msg)

    def on_cancel_bill(self):
        if not self.selected_bill_id:
            messagebox.showwarning("Warning", "Please select a bill to cancel.")
            return
            
        if self.current_status == "Cancelled":
            messagebox.showwarning("Warning", "This bill is already cancelled.")
            return
            
        confirm = messagebox.askyesno("Confirm Cancel", "Are you sure you want to cancel this bill? This cannot be undone.")
        if not confirm:
            return
            
        # Get paid amount to ensure it's 0 before cancelling
        try:
            # We can get it from the amount_entry if it's purely balance, but let's calculate real paid
            # from the UI strings we stored, or just query.
            # In our UI, total amount - balance = paid amount
            # Alternatively, we can let the Service layer check it, but we need to pass current_paid_amount
            # Let's fetch the paid amount from the table. We don't store it in self.
            # Let's fetch it from the db directly via service to be safe, or we can just pass 0 if pending.
            current_paid_amount = 0.0
            if self.current_status != "Pending":
                current_paid_amount = 1.0 # arbitrary non-zero to trigger the block
                
            success, msg = BillingService.cancel_bill(self.selected_bill_id, current_paid_amount)
            if success:
                messagebox.showinfo("Success", msg)
                self.clear_form()
                self.refresh_data()
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", f"Could not cancel bill: {str(e)}")

    def on_generate_receipt(self):
        if not self.selected_bill_id:
            messagebox.showwarning("Warning", "Please select a bill to generate a receipt.")
            return
            
        # Get patient name from combo
        patient_info = self.patient_combo.get()
        
        # Mock Receipt Generation Architecture
        receipt_text = f"""
====================================
      SIMAD HOSPITAL RECEIPT
====================================
Receipt For: Bill #{self.selected_bill_id}
Patient: {patient_info}

Status: {self.current_status}
Outstanding Balance: ${self.current_balance:,.2f}

Thank you for trusting SIMAD Hospital.
====================================
"""
        messagebox.showinfo("Receipt Generated", "Receipt successfully generated.\n\n" + receipt_text)