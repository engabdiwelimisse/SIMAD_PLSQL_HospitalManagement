import customtkinter as ctk

from matplotlib.figure import Figure

from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg
)


class RevenueChartWidget(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        chart_data
    ):

        super().__init__(parent)

        self.chart_data = chart_data

        self.build_chart()

    def build_chart(self):

        dates = [
            row[0].strftime("%d-%b")
            for row in self.chart_data
        ]

        revenues = [
            float(row[1])
            for row in self.chart_data
        ]

        figure = Figure(
            figsize=(5, 4),
            dpi=100
        )

        ax = figure.add_subplot(111)

        ax.plot(
            dates,
            revenues,
            marker="o",
            linewidth=3
        )

        ax.set_title(
            "Revenue Trend"
        )

        ax.set_ylabel(
            "Revenue ($)"
        )

        ax.grid(True)

        canvas = FigureCanvasTkAgg(
            figure,
            self
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )