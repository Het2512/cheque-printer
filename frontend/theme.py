
# ChequeFlow Premium Fintech Theme

NAVY = "#172554"
BLUE = "#2563EB"
INK = "#172033"
MUTED = "#64748B"
BG = "#F3F6FC"
LINE = "#E2E8F0"
CYAN = "#06B6D4"
GREEN = "#10B981"


def _sheet(bg, surface, field, ink, muted, line, title, head):
    return f"""
QWidget {{
    font-family: "Segoe UI";
    font-size: 10pt;
    color: {ink};
}}

QMainWindow, QStackedWidget, QDialog, QMessageBox {{
    background: {bg};
}}

QLabel, QCheckBox {{
    background: transparent;
}}

#title {{
    font-size: 23pt;
    font-weight: 700;
    color: {title};
}}

#stat {{
    font-size: 21pt;
    font-weight: 700;
    color: {title};
}}

#heading {{
    font-size: 12pt;
    font-weight: 650;
    color: {title};
}}

#subtitle {{
    color: {muted};
}}

#card {{
    background: {surface};
    border: 1px solid {line};
    border-top: 3px solid {BLUE};
    border-radius: 12px;
}}

QLineEdit, QComboBox, QTextEdit {{
    background: {field};
    color: {ink};
    border: 1px solid {line};
    border-radius: 7px;
    padding: 8px;
    selection-background-color: {BLUE};
    selection-color: white;
}}

QLineEdit:focus, QComboBox:focus, QTextEdit:focus {{
    border: 2px solid {BLUE};
}}

QComboBox QAbstractItemView {{
    background: {field};
    color: {ink};
    selection-background-color: {BLUE};
    selection-color: white;
}}

QTableWidget {{
    background: {surface};
    alternate-background-color: {bg};
    color: {ink};
    border: 1px solid {line};
    gridline-color: {line};
    selection-background-color: #DBEAFE;
    selection-color: #172554;
    border-radius: 8px;
}}

QHeaderView::section {{
    background: {head};
    color: {title};
    border: none;
    border-bottom: 1px solid {line};
    padding: 10px;
    font-weight: 650;
}}

QPushButton {{
    color: white;
    border: none;
    border-radius: 7px;
    padding: 9px 17px;
    font-weight: 600;
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 {BLUE}, stop:1 {CYAN}
    );
}}

QPushButton:hover {{
    background: #1D4ED8;
}}

QPushButton:pressed {{
    background: #1E40AF;
}}

QPushButton:disabled {{
    background: {line};
    color: {muted};
}}

QProgressBar {{
    background: {field};
    border: 1px solid {line};
    border-radius: 6px;
    text-align: center;
    min-height: 15px;
}}

QProgressBar::chunk {{
    background: {CYAN};
    border-radius: 5px;
}}

QStatusBar {{
    background: {surface};
    color: {muted};
}}

QToolTip {{
    background: {ink};
    color: white;
    border: none;
    padding: 5px;
}}

#sidebar {{
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 #0F172A, stop:1 #172554
    );
}}

#sidebar QLabel {{
    color: #E2E8F0;
}}

#brand {{
    font-size: 19pt;
    font-weight: 700;
    color: white;
}}

#sidebar QPushButton {{
    background: transparent;
    color: #CBD5E1;
    text-align: left;
    padding: 11px 14px;
    border-radius: 7px;
    font-weight: 500;
}}

#sidebar QPushButton:hover {{
    background: #263B60;
    color: white;
}}

#sidebar QPushButton:checked {{
    background: #2563EB;
    color: white;
    font-weight: 700;
}}

"""


# LIGHT THEME
STYLESHEET = _sheet(
    "#F3F6FC",
    "#FFFFFF",
    "#FFFFFF",
    "#172033",
    "#64748B",
    "#E2E8F0",
    "#172554",
    "#EFF6FF"
)


# DARK THEME
DARK = _sheet(
    "#0F172A",
    "#1E293B",
    "#263449",
    "#F1F5F9",
    "#94A3B8",
    "#334155",
    "#F8FAFC",
    "#263449"
)
