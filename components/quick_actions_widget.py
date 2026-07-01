import customtkinter as ctk


class QuickActionsWidget(ctk.CTkFrame):

    def __init__(self, parent, action_callback=None):

        super().__init__(
            parent,
            corner_radius=15
        )

        self.action_callback = action_callback

        title = ctk.CTkLabel(
            self,
            text="Quick Actions",
            font=("Segoe UI", 18, "bold")
        )

        title.pack(
            pady=15
        )

        button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        button_frame.pack(
            pady=10
        )

        buttons = [
            "+ Add Patient",
            "+ Appointment",
            "+ Generate Bill",
            "+ Reports"
        ]

        for text in buttons:

            ctk.CTkButton(
                button_frame,
                text=text,
                width=180,
                command=lambda t=text: self.on_action(t)
            ).pack(
                side="left",
                padx=10
            )

    def on_action(self, action_text):

        if not self.action_callback:
            return

        self.action_callback(action_text)