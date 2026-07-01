import customtkinter as ctk
from tkinter import ttk


class DoctorTable(ctk.CTkFrame):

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
            "Name",
            "Gender",
            "Phone",
            "Email",
            "Department",
            "Specialization"
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings"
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
            "Name",
            width=220
        )

        self.tree.column(
            "Gender",
            width=100,
            anchor="center"
        )

        self.tree.column(
            "Phone",
            width=140
        )

        self.tree.column(
            "Email",
            width=220
        )

        self.tree.column(
            "Department",
            width=160
        )

        self.tree.column(
            "Specialization",
            width=180
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.on_row_selected
        )

        scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

    def load_data(self, doctors):

        self.tree.delete(
            *self.tree.get_children()
        )

        for index, doctor in enumerate(doctors):

            tag = (
                "evenrow"
                if index % 2 == 0
                else "oddrow"
            )

            self.tree.insert(
                "",
                "end",
                values=doctor,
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
