import customtkinter as ctk

from datetime import date, datetime
from tkinter import ttk


class PatientTable(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        select_callback=None
    ):

        super().__init__(parent)

        self.select_callback = (
            select_callback
        )

        self.build_table()
        self.tree.bind(
            "<<TreeviewSelect>>",
            self.on_row_selected
        )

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
            background=[
                ("selected", "#1F6AA5")
            ],
            foreground=[
                ("selected", "white")
            ]
        )

    def build_table(self):

        self.configure_table_style()

        columns = (
            "ID",
            "Full Name",
            "Gender",
            "DOB",
            "Phone",
            "Address",
            "Email"
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=15
        )

        for column in columns:

            self.tree.heading(
                column,
                text=column
            )

        self.tree.column(
            "ID",
            width=70,
            anchor="center"
        )

        self.tree.column(
            "Full Name",
            width=220
        )

        self.tree.column(
            "Gender",
            width=100,
            anchor="center"
        )

        self.tree.column(
            "DOB",
            width=120,
            anchor="center"
        )

        self.tree.column(
            "Phone",
            width=150
        )

        self.tree.column(
            "Address",
            width=220
        )

        self.tree.column(
            "Email",
            width=250
        )

        self.tree.tag_configure(
            "evenrow",
            background="#F5F5F5"
        )

        self.tree.tag_configure(
            "oddrow",
            background="#FFFFFF"
        )

        scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.tree.yview
        )

        x_scrollbar = ttk.Scrollbar(
            self,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set,
            xscrollcommand=x_scrollbar.set
        )

        self.tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        x_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

        self.grid_columnconfigure(
            0,
            weight=1
        )

    def format_dob(self, dob):

        if dob is None:
            return ""

        if isinstance(dob, datetime):
            return dob.strftime("%Y-%m-%d")

        if isinstance(dob, date):
            return dob.isoformat()

        if isinstance(dob, str):
            return dob.split(" ")[0]

        return str(dob)

    def load_data(self, patients):

        self.tree.delete(
            *self.tree.get_children()
        )

        for index, patient in enumerate(patients):

            row_values = list(patient)
            if len(row_values) > 3:
                row_values[3] = self.format_dob(row_values[3])

            tag = (
                "evenrow"
                if index % 2 == 0
                else "oddrow"
            )

            self.tree.insert(
                "",
                "end",
                values=tuple(row_values),
                tags=(tag,)
            )

    def on_row_selected(
        self,
        event
    ):

        selected = (
            self.tree.focus()
        )

        if not selected:
            return

        values = (
            self.tree.item(
                selected,
                "values"
            )
        )

        if self.select_callback:

            self.select_callback(
                values
            )