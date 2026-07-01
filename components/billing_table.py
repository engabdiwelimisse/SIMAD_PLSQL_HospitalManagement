import customtkinter as ctk
from tkinter import ttk

class BillingTable(ctk.CTkFrame):
    def __init__(self, parent, select_callback=None):
        super().__init__(parent)
        self.select_callback = select_callback
        self.build_table()

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold"),
            padding=8,
            background="#1F6AA5",
            foreground="white"
        )
        
        style.map(
            "Treeview.Heading",
            background=[("active", "#144870")]
        )

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=32,
            background="#F9FAFB",
            fieldbackground="#F9FAFB"
        )
        
        style.map(
            "Treeview",
            background=[("selected", "#3B82F6")],
            foreground=[("selected", "white")]
        )

    def build_table(self):
        self.configure_table_style()
        
        # Add scrollbars container
        scroll_frame = ctk.CTkFrame(self)
        scroll_frame.pack(fill="both", expand=True, padx=2, pady=2)
        
        columns = ("Bill ID", "Patient ID", "Patient Name", "Total Amount", "Paid Amount", "Balance", "Status", "Bill Date")
        self.tree = ttk.Treeview(scroll_frame, columns=columns, show="headings")

        # Define headings
        self.tree.heading("Bill ID", text="Bill ID")
        self.tree.heading("Patient ID", text="Patient ID") # Hidden
        self.tree.heading("Patient Name", text="Patient Name")
        self.tree.heading("Total Amount", text="Total Amount")
        self.tree.heading("Paid Amount", text="Paid Amount")
        self.tree.heading("Balance", text="Balance")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Bill Date", text="Bill Date")

        # Define columns
        self.tree.column("Bill ID", width=60, anchor="center")
        self.tree.column("Patient ID", width=0, stretch=False) # Hide Patient ID
        self.tree.column("Patient Name", width=200, anchor="w")
        self.tree.column("Total Amount", width=120, anchor="e")
        self.tree.column("Paid Amount", width=120, anchor="e")
        self.tree.column("Balance", width=120, anchor="e")
        self.tree.column("Status", width=120, anchor="center")
        self.tree.column("Bill Date", width=150, anchor="center")

        # Scrollbars
        vsb = ttk.Scrollbar(scroll_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(scroll_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        scroll_frame.grid_columnconfigure(0, weight=1)
        scroll_frame.grid_rowconfigure(0, weight=1)

        # Tags for status colors
        self.tree.tag_configure("Paid", foreground="#166534") # Dark Green
        self.tree.tag_configure("Pending", foreground="#9A3412") # Dark Orange
        self.tree.tag_configure("Partially Paid", foreground="#1E40AF") # Dark Blue
        self.tree.tag_configure("Cancelled", foreground="#991B1B") # Dark Red

        if self.select_callback:
            self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.select_callback(item["values"])

    def populate(self, rows):
        self.tree.delete(*self.tree.get_children())
        for row in rows:
            # row format: (bill_id, patient_id, patient_name, appt_id, total, date, status, paid, balance)
            bill_id = row[0]
            patient_id = row[1]
            patient_name = row[2]
            total_amount = f"${row[4]:,.2f}"
            status = row[6]
            paid_amount = f"${row[7]:,.2f}"
            balance = f"${row[8]:,.2f}"
            
            # Format date (assuming it's a datetime object)
            bill_date = row[5]
            if hasattr(bill_date, "strftime"):
                bill_date = bill_date.strftime("%Y-%m-%d %H:%M")
            else:
                bill_date = str(bill_date)
                
            display_status = status
            if status == "Paid":
                display_status = "🟢 Paid"
                tag = "Paid"
            elif status == "Pending":
                display_status = "🟡 Pending"
                tag = "Pending"
            elif status == "Partially Paid":
                display_status = "🔵 Partially Paid"
                tag = "Partially Paid"
            elif status == "Cancelled":
                display_status = "🔴 Cancelled"
                tag = "Cancelled"
            else:
                tag = ""
                
            values = (bill_id, patient_id, patient_name, total_amount, paid_amount, balance, display_status, bill_date)
            self.tree.insert("", "end", values=values, tags=(tag,))
