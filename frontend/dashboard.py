import sqlite3
from datetime import date

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt6.QtWidgets import (QAbstractItemView, QFrame, QGridLayout, QHBoxLayout,
                             QHeaderView, QLabel, QTableWidget, QTableWidgetItem,
                             QVBoxLayout, QWidget)

from backend.dashboard_service import format_inr, get_dashboard

from .theme import BLUE, LINE, MUTED

CARDS = [("payments", "Total payment records"), ("batches", "Total batches"),
         ("pending", "Pending records"), ("success", "Successful simulations"),
         ("failed", "Failed records"), ("amount", "Total payment amount")]


def card():
    frame = QFrame(objectName="card")
    return frame, QVBoxLayout(frame)


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 22, 28, 22)
        layout.setSpacing(12)
        layout.addWidget(QLabel("Dashboard", objectName="title"))
        self.error = QLabel(objectName="subtitle")
        layout.addWidget(self.error)

        grid = QGridLayout()
        grid.setSpacing(12)
        self.values = {}
        for i, (key, text) in enumerate(CARDS):
            frame, box = card()
            self.values[key] = QLabel("0", objectName="stat")
            box.addWidget(self.values[key])
            box.addWidget(QLabel(text, objectName="subtitle"))
            grid.addWidget(frame, i // 3, i % 3)
        layout.addLayout(grid)

        lower = QHBoxLayout()
        lower.setSpacing(12)
        frame, box = card()
        box.addWidget(QLabel("Monthly payment amount (₹)", objectName="heading"))
        self.figure = Figure(layout="constrained")
        self.canvas = FigureCanvasQTAgg(self.figure)
        box.addWidget(self.canvas)
        lower.addWidget(frame, 1)

        frame, box = card()
        box.addWidget(QLabel("Recent activity", objectName="heading"))
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["When", "Action", "Details"])
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.table.horizontalHeader().setStretchLastSection(True)
        box.addWidget(self.table)
        lower.addWidget(frame, 1)
        layout.addLayout(lower, 1)

    def refresh(self):
        try:
            data = get_dashboard()
        except sqlite3.Error as exc:
            self.error.setText(f"Could not load the dashboard: {exc}")
            return
        self.error.setText("Live records from your database")
        for key, label in self.values.items():
            label.setText(format_inr(data[key]) if key == "amount" else str(data[key]))

        self.figure.clear()
        axes = self.figure.add_subplot()
        if data["monthly"]:
            months = [date.fromisoformat(m + "-01").strftime("%b %y") for m, _ in data["monthly"]]
            axes.bar(months, [v / 100 for _, v in data["monthly"]], color=BLUE)
            axes.yaxis.set_major_formatter(lambda v, _: f"{v / 100000:g}L")
        else:
            axes.text(0.5, 0.5, "No payments yet", ha="center", color=MUTED)
        axes.spines[["top", "right", "left"]].set_visible(False)
        axes.spines["bottom"].set_color(LINE)
        axes.tick_params(length=0, labelsize=8, colors=MUTED)
        self.canvas.draw_idle()

        self.table.setRowCount(len(data["activity"]))
        for r, row in enumerate(data["activity"]):
            for col, value in enumerate(row):
                self.table.setItem(r, col, QTableWidgetItem(value))