import sqlite3


DATABASE_NAME = "sherdils.db"


# =========================
# DATABASE CONNECTION
# =========================

def connect_db():

    connection = sqlite3.connect(DATABASE_NAME)

    return connection


# =========================
# CREATE TABLES
# =========================

def create_tables():

    connection = connect_db()

    cursor = connection.cursor()

    # USERS TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    # MESSAGES TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender TEXT NOT NULL,
        receiver TEXT NOT NULL,
        message TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)

    connection.commit()
    connection.close()


# =========================
# REGISTER USER
# =========================

def register_user(username, password):

    connection = connect_db()

    cursor = connection.cursor()

    try:

        cursor.execute("""
        INSERT INTO users (username, password)
        VALUES (?, ?)
        """, (username, password))

        connection.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        connection.close()


# =========================
# LOGIN VALIDATION
# =========================

def validate_login(username, password):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
    SELECT * FROM users
    WHERE username = ? AND password = ?
    """, (username, password))

    user = cursor.fetchone()

    connection.close()

    return user is not None


# =========================
# SAVE MESSAGE
# =========================

def save_message(sender, receiver, message, timestamp):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO messages (sender, receiver, message, timestamp)
    VALUES (?, ?, ?, ?)
    """, (sender, receiver, message, timestamp))

    connection.commit()
    connection.close()


# =========================
# LOAD CHAT HISTORY
# =========================

def load_messages(sender, receiver):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
    SELECT sender, message, timestamp
    FROM messages
    WHERE
    (sender = ? AND receiver = ?)
    OR
    (sender = ? AND receiver = ?)
    ORDER BY id ASC
    """, (sender, receiver, receiver, sender))

    messages = cursor.fetchall()

    connection.close()

    return messages