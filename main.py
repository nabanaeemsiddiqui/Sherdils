import sys
from PySide6.QtWidgets import QApplication
from client.login import LoginWindow


def main():
    app = QApplication(sys.argv)

    # Application Name
    app.setApplicationName("Sherdils")

    # Load Military Theme
    try:
        with open("styles/military_theme.qss", "r") as style:
            app.setStyleSheet(style.read())
    except FileNotFoundError:
        print("⚠️ military_theme.qss not found")

    # Open Login Window
    window = LoginWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()