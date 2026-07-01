import customtkinter as ctk


class RecentActivityWidget(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        title,
        items
    ):

        super().__init__(
            parent,
            corner_radius=15
        )

        heading = ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 18, "bold")
        )

        heading.pack(
            pady=(15, 10)
        )

        for item in items:

            row = ctk.CTkLabel(
                self,
                text=item,
                anchor="w"
            )

            row.pack(
                fill="x",
                padx=15,
                pady=5
            )