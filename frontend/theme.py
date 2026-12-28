NAVY, BLUE, INK, MUTED, BG, LINE = (
    "#312E81", "#7C3AED", "#1E1B3A", "#5F5A7A", "#F4F2FF", "#DDD6FE")


def _sheet(bg, surface, field, ink, muted, line, title, head):
    """Every surface gets an explicit colour, so Windows dark mode cannot mix in."""
    return f"""
QWidget {{ font-family: "Segoe UI"; font-size: 10pt; color: {ink}; }}
QMainWindow, QStackedWidget, QDialog, QMessageBox {{ background: {bg}; }}
QLabel, QCheckBox {{ background: transparent; }}
#title {{ font-size: 22pt; font-weight: 700; color: {title}; }}
#stat {{ font-size: 19pt; font-weight: 700; color: {title}; }}
#heading {{ font-weight: 600; color: {title}; }}
#subtitle {{ color: {muted}; }}
#card {{ background: {surface}; border: 1px solid {line};
    border-top: 4px solid #8B5CF6; border-radius: 12px; }}
QLineEdit, QComboBox, QTextEdit {{ background: {field}; color: {ink};
    border: 1px solid {line}; border-radius: 6px; padding: 6px;
    selection-background-color: #7C3AED; selection-color: white; }}
QLineEdit:focus, QComboBox:focus {{ border: 2px solid #8B5CF6; }}
QComboBox QAbstractItemView {{ background: {field}; color: {ink};
    selection-background-color: #7C3AED; selection-color: white; }}
QTableWidget {{ background: {surface}; color: {ink}; border: 1px solid {line};
    gridline-color: {line}; selection-background-color: #7C3AED; selection-color: white; }}
QHeaderView::section, QTableCornerButton::section {{ background: {head}; color: {title};
    border: none; border-right: 1px solid {line}; padding: 7px; font-weight: 600; }}
QPushButton {{ color: white; border: none; border-radius: 8px; padding: 9px 18px;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #7C3AED, stop:1 #DB2777); }}
QPushButton:hover {{ background: #6D28D9; }}
QPushButton:disabled {{ background: {line}; color: {muted}; }}
QProgressBar {{ background: {field}; border: 1px solid {line}; border-radius: 6px;
    text-align: center; }}
QProgressBar::chunk {{ background: #14B8A6; border-radius: 5px; }}
QStatusBar {{ background: {surface}; color: {muted}; }}
QToolTip {{ background: {field}; color: {ink}; }}
#sidebar {{ background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
    stop:0 #312E81, stop:1 #701A75); }}
#sidebar QLabel {{ color: white; }}
#brand {{ font-size: 18pt; font-weight: 700; }}
#sidebar QPushButton {{ background: transparent; color: #E9E5FF;
    text-align: left; padding: 11px 14px; }}
#sidebar QPushButton:hover {{ background: rgba(255,255,255,0.14); color: white; }}
#sidebar QPushButton:checked {{ background: #14B8A6; color: #062A26; font-weight: 700; }}
"""


STYLESHEET = _sheet(BG, "#FFFFFF", "#FFFFFF", INK, MUTED, LINE, NAVY, "#EDE9FE")
DARK = _sheet("#151226", "#201C38", "#2A2547", "#F1EEFF", "#BDB5DD", "#453E6B",
              "#FFFFFF", "#2F2955")