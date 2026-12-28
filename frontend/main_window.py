from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QButtonGroup, QHBoxLayout, QLabel, QMainWindow,
                             QPushButton, QStackedWidget, QVBoxLayout, QWidget)

from .batches_page import BatchesPage
from .dashboard import DashboardPage
from .history_page import HistoryPage
from .import_page import ImportPage
from .payments_page import PaymentsPage
from .preview_page import PreviewPage
from .settings_page import SettingsPage
from .simulation_page import SimulationPage
from .cheque_page import ChequePage

NAVIGATION = [
    ("▦", "Dashboard", DashboardPage), ("⇪", "Import Payments", ImportPage),
    ("₹", "Payments", PaymentsPage), ("▤", "Batch Management", BatchesPage),
    ("◫", "Preview", PreviewPage), ("▶", "Simulation", SimulationPage),
    ("◷", "History && Reports", HistoryPage), ("⚙", "Settings", SettingsPage),
    ("✎", "Print Cheque", ChequePage),
]


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ChequeFlow (simulation prototype)")
        self.resize(1200, 760)
        self.setMinimumSize(960, 620)

        root = QWidget()
        row = QHBoxLayout(root)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)

        sidebar = QWidget(objectName="sidebar")
        sidebar.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        sidebar.setFixedWidth(230)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(14, 22, 14, 18)
        side.addWidget(QLabel("ChequeFlow", objectName="brand"))
        side.addSpacing(22)

        self.pages = QStackedWidget()
        self.buttons = QButtonGroup(self)
        for index, (icon, name, page) in enumerate(NAVIGATION):
            button = QPushButton(f"{icon}   {name}", checkable=True)
            self.buttons.addButton(button, index)
            side.addWidget(button)
            self.pages.addWidget(page())
        side.addStretch()
        side.addWidget(QLabel("Simulation only"))

        self.buttons.idClicked.connect(self.pages.setCurrentIndex)
        self.pages.currentChanged.connect(self.refresh_page)
        self.buttons.button(0).setChecked(True)
        row.addWidget(sidebar)
        row.addWidget(self.pages, 1)
        self.setCentralWidget(root)
        self.statusBar().showMessage("Database ready")
        self.refresh_page(0)

    def refresh_page(self, index):
        refresh = getattr(self.pages.widget(index), "refresh", None)
        if refresh:
            refresh()