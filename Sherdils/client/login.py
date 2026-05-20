from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

from PySide6.QtCore import Qt

from client.dashboard import DashboardWindow

from database.database import (
    create_tables,
    register_user,
    validate_login
)


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Create database tables
        create_tables()

        self.setWindowTitle("Sherdils - Secure Login")
        self.setFixedSize(420, 520)

        self.setup_ui()

    def setup_ui(self):

        # =========================
        # TITLE
        # =========================

        self.title = QLabel("SHERDILS")
        self.title.setObjectName("title")

        self.subtitle = QLabel(
            "Secure Tactical Communication"
        )

        self.subtitle.setObjectName("subtitle")

        # =========================
        # USERNAME INPUT
        # =========================

        self.username_input = QLineEdit()

        self.username_input.setPlaceholderText(
            "Enter Username"
        )

        # =========================
        # PASSWORD INPUT
        # =========================

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Enter Password"
        )

        self.password_input.setEchoMode(
            QLineEdit.Password
        )

        # =========================
        # LOGIN BUTTON
        # =========================

        self.login_button = QPushButton(
            "ACCESS SYSTEM"
        )

        self.login_button.clicked.connect(
            self.login
        )

        # =========================
        # REGISTER BUTTON
        # =========================

        self.register_button = QPushButton(
            "REGISTER OPERATOR"
        )

        self.register_button.clicked.connect(
            self.register
        )

        # =========================
        # EXIT BUTTON
        # =========================

        self.exit_button = QPushButton("EXIT")

        self.exit_button.clicked.connect(
            self.close
        )

        # =========================
        # LAYOUT
        # =========================

        layout = QVBoxLayout()

        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(18)

        layout.addWidget(self.title)
        layout.addWidget(self.subtitle)

        layout.addSpacing(30)

        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)

        layout.addSpacing(20)

        layout.addWidget(self.login_button)
        layout.addWidget(self.register_button)
        layout.addWidget(self.exit_button)

        self.setLayout(layout)

    # =========================
    # LOGIN FUNCTION
    # =========================

    def login(self):

        username = self.username_input.text()
        password = self.password_input.text()

        if not username or not password:

            QMessageBox.warning(
                self,
                "ERROR",
                "Please fill all fields."
            )

            return

        valid = validate_login(username, password)

        if valid:

            self.dashboard = DashboardWindow(username)
            self.dashboard.show()

            self.close()

        else:

            QMessageBox.warning(
                self,
                "ACCESS DENIED",
                "Invalid Credentials"
            )

    # =========================
    # REGISTER FUNCTION
    # =========================

    def register(self):

        username = self.username_input.text()
        password = self.password_input.text()

        if not username or not password:

            QMessageBox.warning(
                self,
                "ERROR",
                "Please fill all fields."
            )

            return

        success = register_user(username, password)

        if success:

            QMessageBox.information(
                self,
                "SUCCESS",
                "Operator Registered Successfully."
            )

        else:

            QMessageBox.warning(
                self,
                "ERROR",
                "Username already exists."
            )