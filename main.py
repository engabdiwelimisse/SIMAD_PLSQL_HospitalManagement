import customtkinter as ctk

from config.app_config import *

from screens.login.login_screen import LoginScreen

ctk.set_appearance_mode(THEME)

ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title(APP_NAME)

app.geometry(
    f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
)

# Open the app window in maximized/fullscreen mode automatically
app.state("zoomed")

LoginScreen(app)

app.mainloop()