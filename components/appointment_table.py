import customtkinter as ctk
from tkinter import ttk

class AppointmentTable(ctk.CTkFrame):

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
            padding=8
        )

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=32
        )

        style.map(
            "Treeview",
            background=[("selected", "#1F6AA5")],
            foreground=[("selected", "white")]
        )

    def build_table(self):
        self.configure_table_style()

        columns = (
            "ID",
            "Patient",
            "Doctor",
            "Date",
            "Time",
            "Status"
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings"
        )

        # Status based row colors
        self.tree.tag_configure("Scheduled", background="#E8F4F8") # Light blue
        self.tree.tag_configure("Completed", background="#E8F8E8") # Light green
        self.tree.tag_configure("Cancelled", background="#F8E8E8", foreground="#8B0000") # Light red with dark text

        for column in columns:
            self.tree.heading(column, text=column, command=lambda _col=column: self.treeview_sort_column(self.tree, _col, False))

        self.tree.column("ID", width=60, anchor="center")
        self.tree.column("Patient", width=180)
        self.tree.column("Doctor", width=180)
        self.tree.column("Date", width=100, anchor="center")
        self.tree.column("Time", width=80, anchor="center")
        self.tree.column("Status", width=100, anchor="center")

        self.tree.bind("<<TreeviewSelect>>", self.on_row_selected)

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def treeview_sort_column(self, tv, col, reverse):
        l = [(tv.set(k, col), k) for k in tv.get_children('')]
        try:
            l.sort(key=lambda t: int(t[0]), reverse=reverse)
        except ValueError:
            l.sort(reverse=reverse)
        
        for index, (val, k) in enumerate(l):
            tv.move(k, '', index)
            
        tv.heading(col, command=lambda: self.treeview_sort_column(tv, col, not reverse))

    def load_data(self, appointments):
        self.tree.delete(*self.tree.get_children())

        for index, appt in enumerate(appointments):
            appt_id, patient, doctor, dt, status = appt
            date_str = dt.strftime("%Y-%m-%d") if dt else ""
            time_str = dt.strftime("%H:%M") if dt else ""

            formatted_appt = (appt_id, patient, doctor, date_str, time_str, status)

            # Use status as the tag for color coding
            self.tree.insert("", "end", values=formatted_appt, tags=(status,))

    def on_row_selected(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        if self.select_callback:
            self.select_callback(values)
