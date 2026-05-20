from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QListWidget,
    QTextEdit
)

from client.chat_window import ChatWindow


class DashboardWindow(QMainWindow):

    def __init__(self, current_user):
        super().__init__()

        # Logged in user
        self.current_user = current_user

        self.setWindowTitle(
            "Sherdils - Tactical Dashboard"
        )

        self.setFixedSize(1000, 650)

        self.setup_ui()

    # =========================
    # UI
    # =========================

    def setup_ui(self):

        # Main container widget
        container = QWidget()

        # =========================
        # LEFT PANEL
        # =========================

        self.logo = QLabel("SHERDILS")
        self.logo.setObjectName("dashboardTitle")

        self.status_label = QLabel(
            "● ENCRYPTED NETWORK ACTIVE"
        )

        self.status_label.setObjectName(
            "statusLabel"
        )

        self.users_label = QLabel(
            "ACTIVE OPERATORS"
        )

        self.user_list = QListWidget()

        # Demo Users
        users = [
            "Alpha Squad",
            "Bravo Unit",
            "Command Center",
            "Recon Team"
        ]

        # Don't show yourself
        for user in users:

            if user != self.current_user:
                self.user_list.addItem(user)

        self.open_chat_button = QPushButton(
            "OPEN SECURE CHANNEL"
        )

        self.open_chat_button.clicked.connect(
            self.open_chat
        )

        left_layout = QVBoxLayout()

        left_layout.addWidget(self.logo)
        left_layout.addWidget(self.status_label)

        left_layout.addSpacing(20)

        left_layout.addWidget(self.users_label)
        left_layout.addWidget(self.user_list)

        left_layout.addWidget(
            self.open_chat_button
        )

        # =========================
        # RIGHT PANEL
        # =========================

        self.activity_label = QLabel(
            "TACTICAL ACTIVITY LOG"
        )

        self.activity_log = QTextEdit()

        self.activity_log.setReadOnly(True)

        self.activity_log.append(
            "[SYSTEM] Secure connection established."
        )

        self.activity_log.append(
            "[SYSTEM] Encryption protocols active."
        )

        self.activity_log.append(
            "[INFO] Awaiting secure transmissions..."
        )

        self.activity_log.append(
            "[NETWORK] LAN communication initialized."
        )

        right_layout = QVBoxLayout()

        right_layout.addWidget(
            self.activity_label
        )

        right_layout.addWidget(
            self.activity_log
        )

        # =========================
        # MAIN LAYOUT
        # =========================

        main_layout = QHBoxLayout()

        main_layout.addLayout(left_layout, 30)
        main_layout.addLayout(right_layout, 70)

        container.setLayout(main_layout)

        self.setCentralWidget(container)

    # =========================
    # OPEN CHAT
    # =========================

    def open_chat(self):

        selected_user = self.user_list.currentItem()

        if selected_user:

            username = selected_user.text()

            self.chat_window = ChatWindow(
                username,
                self.current_user
            )

            self.chat_window.show()