import customtkinter as ctk
from tkinter import ttk

class PaymentHistoryTable(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.build_table()

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold"),
            padding=8,
            background="#0F172A", # Darker background for history
            foreground="white"
        )
        
        style.map(
            "Treeview.Heading",
            background=[("active", "#1E293B")]
        )

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=32,
            background="#F8FAFC",
            fieldbackground="#F8FAFC"
        )
        
        style.map(
            "Treeview",
            background=[("selected", "#64748B")],
            foreground=[("selected", "white")]
        )

    def build_table(self):
        self.configure_table_style()
        
        scroll_frame = ctk.CTkFrame(self)
        scroll_frame.pack(fill="both", expand=True, padx=2, pady=2)
        
        columns = ("Payment ID", "Bill ID", "Patient Name", "Amount Paid", "Method", "Payment Date")
        self.tree = ttk.Treeview(scroll_frame, columns=columns, show="headings")

        self.tree.heading("Payment ID", text="Payment ID")
        self.tree.heading("Bill ID", text="Bill ID")
        self.tree.heading("Patient Name", text="Patient Name")
        self.tree.heading("Amount Paid", text="Amount Paid")
        self.tree.heading("Method", text="Payment Method")
        self.tree.heading("Payment Date", text="Payment Date")

        self.tree.column("Payment ID", width=80, anchor="center")
        self.tree.column("Bill ID", width=80, anchor="center")
        self.tree.column("Patient Name", width=200, anchor="w")
        self.tree.column("Amount Paid", width=120, anchor="e")
        self.tree.column("Method", width=120, anchor="center")
        self.tree.column("Payment Date", width=160, anchor="center")

        vsb = ttk.Scrollbar(scroll_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(scroll_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        scroll_frame.grid_columnconfigure(0, weight=1)
        scroll_frame.grid_rowconfigure(0, weight=1)

    def populate(self, rows):
        self.tree.delete(*self.tree.get_children())
        for row in rows:
            # row format: (payment_id, bill_id, patient_name, amount_paid, payment_method, payment_date)
            payment_id = row[0]
            bill_id = row[1]
            patient_name = row[2]
            amount_paid = f"${row[3]:,.2f}"
            method = row[4]
            
            # Format date
            payment_date = row[5]
            if hasattr(payment_date, "strftime"):
                payment_date = payment_date.strftime("%Y-%m-%d %H:%M")
            else:
                payment_date = str(payment_date)
                
            values = (payment_id, bill_id, patient_name, amount_paid, method, payment_date)
            self.tree.insert("", "end", values=values)
