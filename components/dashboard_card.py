import customtkinter as ctk


class DashboardCard(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        title,
        value,
        icon,
        color,
        percentage=None
    ):

        super().__init__(
            parent,
            corner_radius=15,
            fg_color=color,
            height=140
        )

        self.grid_propagate(False)

        self.columnconfigure(0, weight=1)

        icon_label = ctk.CTkLabel(
            self,
            text=icon,
            font=("Segoe UI Emoji", 28)
        )

        icon_label.grid(
            row=0,
            column=0,
            pady=(15, 5)
        )

        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 16, "bold")
        )

        title_label.grid(
            row=1,
            column=0
        )

        value_label = ctk.CTkLabel(
            self,
            text=str(value),
            font=("Segoe UI", 28, "bold")
        )

        value_label.grid(
            row=2,
            column=0,
            pady=5
        )

        if percentage:

            percent_label = ctk.CTkLabel(
                self,
                text=percentage,
                font=("Segoe UI", 12)
            )

            percent_label.grid(
                row=3,
                column=0,
                pady=(0, 10)
            )