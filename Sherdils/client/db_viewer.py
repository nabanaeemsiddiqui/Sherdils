import sqlite3

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QPushButton,
    QLineEdit
)

from PySide6.QtCore import QTimer


DB_NAME = "sherdils.db"


class ControlRoomDashboard(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("SHERDILS - CONTROL ROOM DASHBOARD")
        self.setFixedSize(900, 650)

        self.setup_ui()

        # auto refresh
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_data)
        self.timer.start(2000)

        self.load_data()

    # =========================
    # UI
    # =========================

    def setup_ui(self):

        self.title = QLabel("TACTICAL CONTROL ROOM")
        self.status = QLabel("SYSTEM STATUS: ONLINE")

        # SEARCH
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search intelligence logs...")

        self.search_btn = QPushButton("ANALYZE")
        self.search_btn.clicked.connect(self.search_data)

        # PANELS (FIXED: NOW PROPERLY CREATED)
        self.users_panel = QTextEdit()
        self.users_panel.setReadOnly(True)

        self.messages_panel = QTextEdit()
        self.messages_panel.setReadOnly(True)

        self.stats_panel = QTextEdit()
        self.stats_panel.setReadOnly(True)

        # BUTTONS
        self.refresh_btn = QPushButton("MANUAL REFRESH")
        self.refresh_btn.clicked.connect(self.load_data)

        # LAYOUTS
        top = QHBoxLayout()
        top.addWidget(self.search_input)
        top.addWidget(self.search_btn)

        panels = QHBoxLayout()
        panels.addWidget(self.users_panel)
        panels.addWidget(self.messages_panel)
        panels.addWidget(self.stats_panel)

        layout = QVBoxLayout()
        layout.addWidget(self.title)
        layout.addWidget(self.status)
        layout.addLayout(top)
        layout.addLayout(panels)
        layout.addWidget(self.refresh_btn)

        self.setLayout(layout)

    # =========================
    # LOAD DATA
    # =========================

    def load_data(self):

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()

        cursor.execute("SELECT * FROM messages")
        messages = cursor.fetchall()

        conn.close()

        # USERS
        self.users_panel.clear()
        self.users_panel.append("=== ACTIVE USERS ===\n")

        for u in users:
            self.users_panel.append(f"🟢 NODE :: {u}")

        # MESSAGES
        self.messages_panel.clear()
        self.messages_panel.append("=== MESSAGE TRAFFIC ===\n")

        for m in messages:
            self.messages_panel.append(f"📡 SIGNAL :: {m}")

        # STATS (FIXED)
        self.stats_panel.clear()
        self.stats_panel.append("=== COMMAND METRICS ===\n")
        self.stats_panel.append(f"ACTIVE NODES: {len(users)}")
        self.stats_panel.append(f"TOTAL SIGNALS: {len(messages)}")
        self.stats_panel.append("ENCRYPTION: ENABLED")
        self.stats_panel.append("LINK STATUS: STABLE")

    # =========================
    # SEARCH
    # =========================

    def search_data(self):

        keyword = self.search_input.text().strip()

        if not keyword:
            return

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        self.messages_panel.clear()
        self.messages_panel.append(f"=== SEARCH: {keyword} ===\n")

        cursor.execute(
            "SELECT * FROM messages WHERE message LIKE ?",
            (f"%{keyword}%",)
        )

        results = cursor.fetchall()

        for r in results:
            self.messages_panel.append(str(r))

        conn.close()