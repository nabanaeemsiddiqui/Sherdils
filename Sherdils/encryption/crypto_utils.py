import os
from cryptography.fernet import Fernet


KEY_FILE = "secret.key"


# =========================
# LOAD / CREATE SHARED KEY
# =========================

def load_or_create_key():

    # If key already exists
    if os.path.exists(KEY_FILE):

        with open(KEY_FILE, "rb") as file:
            return file.read()

    # Otherwise create one
    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    return key


# =========================
# CRYPTO ENGINE
# =========================

class CryptoEngine:

    def __init__(self):

        self.key = load_or_create_key()

        self.cipher = Fernet(self.key)

    # -------------------------
    # ENCRYPT
    # -------------------------

    def encrypt(self, message):

        encrypted = self.cipher.encrypt(
            message.encode()
        )

        return encrypted.decode()

    # -------------------------
    # DECRYPT
    # -------------------------

    def decrypt(self, encrypted_message):

        try:

            decrypted = self.cipher.decrypt(
                encrypted_message.encode()
            )

            return decrypted.decode()

        except Exception:

            return "[DECRYPTION FAILED]"