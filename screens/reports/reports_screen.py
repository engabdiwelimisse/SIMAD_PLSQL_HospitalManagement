import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, date, timedelta

from services.report_service import ReportService
from utils.session_manager import SessionManager


class ReportsScreen(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.role = SessionManager.current_role
        self.access = ReportService.get_role_access(self.role)
        
        self.trees = {}  # Store treeviews by tab name
        self.current_data = {} # Store data by tab name for export
        self.current_headers = {} # Store headers by tab name

        self.configure_table_style()
        self.build_ui()
        self.refresh_all()

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Report.Treeview.Heading", font=("Segoe UI", 11, "bold"),
                        padding=10, background="#1F6AA5", foreground="white")
        style.map("Report.Treeview.Heading", background=[("active", "#144870")])
        style.configure("Report.Treeview", font=("Segoe UI", 10), rowheight=32,
                        background="#F9FAFB", fieldbackground="#F9FAFB")
        style.map("Report.Treeview", background=[("selected", "#3B82F6")],
                  foreground=[("selected", "white")])

    def build_ui(self):
        self.pack_propagate(False)

        # ── TOP: Title & Filters ──
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=20, pady=(15, 0))

        ctk.CTkLabel(header_frame, text="📊 Business Intelligence & Reports",
                     font=("Segoe UI", 24, "bold")).pack(side="left")

        filter_frame = ctk.CTkFrame(self, fg_color="#F8FAFC", corner_radius=8,
                                    border_width=1, border_color="#E2E8F0")
        filter_frame.pack(fill="x", padx=20, pady=(15, 10))

        # Filters
        ctk.CTkLabel(filter_frame, text="Date Range:", font=("Segoe UI", 12, "bold")
                     ).pack(side="left", padx=(15, 5), pady=12)

        default_start = (date.today() - timedelta(days=30)).strftime("%Y-%m-%d")
        default_end = date.today().strftime("%Y-%m-%d")

        self.start_date_entry = ctk.CTkEntry(filter_frame, width=120, placeholder_text="YYYY-MM-DD")
        self.start_date_entry.pack(side="left", padx=5, pady=12)
        self.start_date_entry.insert(0, default_start)

        ctk.CTkLabel(filter_frame, text="to").pack(side="left", padx=5, pady=12)

        self.end_date_entry = ctk.CTkEntry(filter_frame, width=120, placeholder_text="YYYY-MM-DD")
        self.end_date_entry.pack(side="left", padx=5, pady=12)
        self.end_date_entry.insert(0, default_end)

        ctk.CTkLabel(filter_frame, text="Department:", font=("Segoe UI", 12, "bold")
                     ).pack(side="left", padx=(20, 5), pady=12)

        dept_values = ["All"]
        ok, depts = ReportService.get_departments()
        if ok:
            dept_values += [d[0] for d in depts]
        self.dept_combo = ctk.CTkComboBox(filter_frame, values=dept_values, width=180)
        self.dept_combo.set("All")
        self.dept_combo.pack(side="left", padx=5, pady=12)

        ctk.CTkButton(filter_frame, text="🔍 Apply Filters", width=120,
                      fg_color="#0284C7", hover_color="#0369A1",
                      command=self.refresh_all).pack(side="left", padx=(20, 5), pady=12)


        # ── TAB VIEW ──
        self.tabview = ctk.CTkTabview(self, corner_radius=10)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Build tabs based on access
        if self.access.get("Overview", False):
            self.tab_overview = self.tabview.add("Overview")
            self.build_overview_tab(self.tab_overview)
            
        if self.access.get("Patients", False):
            t = self.tabview.add("Patient Reports")
            self.build_data_tab(t, "Patients", ["ID", "Full Name", "Gender", "DOB", "Phone", "Address", "Email"])
            
        if self.access.get("Doctors", False):
            t = self.tabview.add("Doctor Reports")
            self.build_data_tab(t, "Doctors", ["ID", "Full Name", "Gender", "Phone", "Email", "Department", "Specialization"])
            
        if self.access.get("Appointments", False):
            t = self.tabview.add("Appointment Reports")
            self.build_data_tab(t, "Appointments", ["ID", "Patient", "Doctor", "Department", "Date", "Status"])
            
        if self.access.get("Billing", False):
            t1 = self.tabview.add("Billing Reports")
            self.build_data_tab(t1, "Billing", ["Bill ID", "Patient", "Total", "Paid", "Balance", "Status", "Date"])
            
            t2 = self.tabview.add("Revenue Reports")
            self.build_data_tab(t2, "Revenue", ["Payment ID", "Bill ID", "Patient", "Amount", "Method", "Date"])


    def build_overview_tab(self, parent):
        # A grid of stat cards
        self.stat_cards = {}
        
        grid_frame = ctk.CTkFrame(parent, fg_color="transparent")
        grid_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        cards = [
            ("total_revenue", "Total Revenue 💰", "#10B981"),
            ("total_patients", "Total Patients 👤", "#3B82F6"),
            ("total_appointments", "Total Appointments 📅", "#8B5CF6"),
            ("total_doctors", "Total Doctors 👨‍⚕️", "#F59E0B"),
            ("pending_bills", "Pending Bills ⏳", "#EF4444"),
            ("completed_appointments", "Completed Visits ✅", "#059669"),
            ("cancelled_appointments", "Cancelled Visits ❌", "#DC2626"),
            ("paid_bills", "Fully Paid Bills 💵", "#0EA5E9"),
        ]
        
        row, col = 0, 0
        for key, title, color in cards:
            card = ctk.CTkFrame(grid_frame, fg_color="white", corner_radius=10, 
                                border_width=1, border_color="#E2E8F0")
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            grid_frame.grid_columnconfigure(col, weight=1)
            
            ctk.CTkLabel(card, text=title, font=("Segoe UI", 14, "bold"), text_color="#475569").pack(pady=(15, 5))
            val_label = ctk.CTkLabel(card, text="0", font=("Segoe UI", 28, "bold"), text_color=color)
            val_label.pack(pady=(0, 15))
            
            self.stat_cards[key] = val_label
            
            col += 1
            if col > 3:
                col = 0
                row += 1

    def build_data_tab(self, parent, report_name, headers):
        # 1. Treeview area
        table_frame = ctk.CTkFrame(parent, corner_radius=8)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        tree_scroll_y = ttk.Scrollbar(table_frame, orient="vertical")
        tree_scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        tree = ttk.Treeview(table_frame, style="Report.Treeview",
                            yscrollcommand=tree_scroll_y.set,
                            xscrollcommand=tree_scroll_x.set)
        tree_scroll_y.configure(command=tree.yview)
        tree_scroll_x.configure(command=tree.xview)

        tree.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        tree_scroll_y.grid(row=0, column=1, sticky="ns")
        tree_scroll_x.grid(row=1, column=0, sticky="ew")
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)
        
        # Tags for colors
        tree.tag_configure("Red", foreground="#DC2626")
        tree.tag_configure("Green", foreground="#16A34A")
        tree.tag_configure("Blue", foreground="#2563EB")

        tree["columns"] = headers
        tree["show"] = "headings"
        for col in headers:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor="center")

        self.trees[report_name] = tree
        self.current_headers[report_name] = headers
        self.current_data[report_name] = []

        # 2. Export bottom bar
        export_frame = ctk.CTkFrame(parent, fg_color="transparent")
        export_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        ctk.CTkButton(export_frame, text=f"📥 Export {report_name} to CSV", 
                      fg_color="#10B981", hover_color="#059669", font=("Segoe UI", 12, "bold"),
                      command=lambda r=report_name: self.export_csv(r)).pack(side="right")


    # ──────────────────────────────────────
    # DATA LOADING & FILTERING
    # ──────────────────────────────────────
    def get_date_filters(self):
        start = end = None
        try:
            start_str = self.start_date_entry.get().strip()
            if start_str: start = datetime.strptime(start_str, "%Y-%m-%d").date()
        except ValueError: pass
        try:
            end_str = self.end_date_entry.get().strip()
            if end_str: end = datetime.strptime(end_str, "%Y-%m-%d").date()
        except ValueError: pass
        return start, end

    def refresh_all(self):
        start, end = self.get_date_filters()
        dept = self.dept_combo.get()

        # Update Overview
        if hasattr(self, 'stat_cards'):
            ok, stats = ReportService.get_overview_stats(start, end)
            if ok:
                for key, label in self.stat_cards.items():
                    val = stats.get(key, 0)
                    if 'revenue' in key:
                        label.configure(text=f"${val:,.2f}")
                    else:
                        label.configure(text=str(val))

        # Update Patients
        if "Patients" in self.trees:
            ok, rows = ReportService.get_patient_report(start, end)
            data = []
            if ok:
                for r in rows:
                    v = list(r)
                    if hasattr(v[3], 'strftime'): v[3] = v[3].strftime("%Y-%m-%d")
                    data.append(v)
            self._update_tree("Patients", data)

        # Update Doctors
        if "Doctors" in self.trees:
            ok, rows = ReportService.get_doctor_report(dept)
            self._update_tree("Doctors", rows if ok else [])

        # Update Appointments
        if "Appointments" in self.trees:
            ok, rows = ReportService.get_appointment_report(start, end, dept)
            data = []
            if ok:
                for r in rows:
                    v = list(r)
                    if hasattr(v[4], 'strftime'): v[4] = v[4].strftime("%Y-%m-%d %H:%M")
                    data.append(v)
            self._update_tree("Appointments", data)

        # Update Billing
        if "Billing" in self.trees:
            ok, rows = ReportService.get_billing_report(start, end)
            data = []
            if ok:
                for r in rows:
                    v = list(r)
                    v[2] = f"${float(v[2]):,.2f}" if v[2] else "$0.00"
                    v[3] = f"${float(v[3]):,.2f}" if v[3] else "$0.00"
                    v[4] = f"${float(v[4]):,.2f}" if v[4] else "$0.00"
                    if hasattr(v[6], 'strftime'): v[6] = v[6].strftime("%Y-%m-%d")
                    data.append(v)
            self._update_tree("Billing", data)

        # Update Revenue
        if "Revenue" in self.trees:
            ok, rows = ReportService.get_revenue_report(start, end)
            data = []
            if ok:
                for r in rows:
                    v = list(r)
                    v[3] = f"${float(v[3]):,.2f}" if v[3] else "$0.00"
                    if hasattr(v[5], 'strftime'): v[5] = v[5].strftime("%Y-%m-%d %H:%M")
                    data.append(v)
            self._update_tree("Revenue", data)

    def _update_tree(self, report_name, data):
        self.current_data[report_name] = data
        tree = self.trees[report_name]
        
        # Clear existing
        tree.delete(*tree.get_children())
        
        # Insert new
        for row in data:
            tag = ""
            row_str = str(row).lower()
            if "cancelled" in row_str or "pending" in row_str: tag = "Red"
            elif "completed" in row_str or "paid" in row_str: tag = "Green"
            elif "scheduled" in row_str: tag = "Blue"
            tree.insert("", "end", values=row, tags=(tag,))

    # ──────────────────────────────────────
    # EXPORTS
    # ──────────────────────────────────────
    def export_csv(self, report_name):
        data = self.current_data.get(report_name, [])
        headers = self.current_headers.get(report_name, [])
        
        if not data:
            messagebox.showwarning("Warning", f"No data to export for {report_name}.")
            return
            
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv", filetypes=[("CSV files", "*.csv"), ("All", "*.*")],
            initialfile=f"{report_name}_{date.today().strftime('%Y%m%d')}.csv"
        )
        if filepath:
            ok, msg = ReportService.export_csv(filepath, headers, data)
            if ok: messagebox.showinfo("Success", "Excel-ready CSV exported successfully!")
            else: messagebox.showerror("Error", msg)
