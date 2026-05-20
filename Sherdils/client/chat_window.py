import socket
import threading

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QTextEdit,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)

from PySide6.QtCore import QDateTime

from encryption.crypto_utils import CryptoEngine


HOST = "127.0.0.1"
PORT = 6666


class ChatWindow(QWidget):

    def __init__(self, username, current_user):
        super().__init__()

        # Target user
        self.username = username

        # Logged-in user
        self.current_user = current_user

        # Encryption
        self.crypto = CryptoEngine()

        # =========================
        # SOCKET CONNECTION
        # =========================

        self.client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        self.client.connect((HOST, PORT))

        # Send username to server
        self.client.send(
            self.current_user.encode()
        )

        self.setWindowTitle(
            f"Secure Channel - {self.username}"
        )

        self.setFixedSize(700, 550)

        self.setup_ui()

        # =========================
        # RECEIVE THREAD
        # =========================

        self.receive_thread = threading.Thread(
            target=self.receive_messages
        )

        self.receive_thread.daemon = True
        self.receive_thread.start()

    # =========================
    # UI
    # =========================

    def setup_ui(self):

        self.channel_label = QLabel(
            f"SECURE CHANNEL ACTIVE : {self.username}"
        )

        self.channel_label.setObjectName(
            "channelLabel"
        )

        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)

        self.message_input = QLineEdit()

        self.message_input.setPlaceholderText(
            "Enter Secure Message..."
        )

        self.send_button = QPushButton(
            "TRANSMIT"
        )

        self.send_button.clicked.connect(
            self.send_message
        )

        input_layout = QHBoxLayout()

        input_layout.addWidget(
            self.message_input
        )

        input_layout.addWidget(
            self.send_button
        )

        main_layout = QVBoxLayout()

        main_layout.addWidget(
            self.channel_label
        )

        main_layout.addWidget(
            self.chat_area
        )

        main_layout.addLayout(
            input_layout
        )

        self.setLayout(main_layout)

    # =========================
    # SEND MESSAGE
    # =========================

    def send_message(self):

        message = self.message_input.text()

        if message.strip():

            time = (
                QDateTime.currentDateTime()
                .toString("hh:mm:ss")
            )

            # Encrypt
            encrypted = self.crypto.encrypt(
                message
            )

            # sender|receiver|message|time
            formatted = (
                f"{self.current_user}|"
                f"{self.username}|"
                f"{encrypted}|"
                f"{time}"
            )

            # Send to server
            self.client.send(
                formatted.encode()
            )

            # Show locally
            self.chat_area.append(
                f"[{time}] YOU : {message}"
            )

            self.message_input.clear()

    # =========================
    # RECEIVE MESSAGE
    # =========================

    def receive_messages(self):

        while True:

            try:

                message = (
                    self.client.recv(4096)
                    .decode()
                )

                sender, receiver, encrypted_msg, time = (
                    message.split("|")
                )

                # ONLY SHOW IF MESSAGE IS FOR ME
                if receiver == self.current_user:

                    decrypted = self.crypto.decrypt(
                        encrypted_msg
                    )

                    self.chat_area.append(
                        f"[{time}] "
                        f"{sender} : {decrypted}"
                    )

            except:
                break