import customtkinter as ctk

from matplotlib.figure import Figure

from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg
)


class PieChartWidget(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        chart_data
    ):

        super().__init__(parent)

        self.chart_data = chart_data

        self.build_chart()

    def build_chart(self):

        labels = [
            row[0]
            for row in self.chart_data
        ]

        values = [
            row[1]
            for row in self.chart_data
        ]

        figure = Figure(
            figsize=(4, 4),
            dpi=100
        )

        ax = figure.add_subplot(111)

        ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title(
            "Appointment Status"
        )

        canvas = FigureCanvasTkAgg(
            figure,
            self
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )