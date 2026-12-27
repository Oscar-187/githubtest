import getpass
import hashlib
import hmac
import os
import sqlite3
from datetime import datetime


DB_FILE = "student_vault.db"


def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16)

    key = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 100000
    )
    return salt.hex(), key.hex()


def verify_password(password, salt_hex, hash_hex):
    salt = bytes.fromhex(salt_hex)
    _, new_hash = hash_password(password, salt)
    return hmac.compare_digest(new_hash, hash_hex)


def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute(
        """CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS profile(
            user_id INTEGER PRIMARY KEY,
            full_name TEXT,
            student_id TEXT,
            university_id TEXT,
            program TEXT,
            year_of_study TEXT,
            email TEXT,
            phone TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS documents(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            doc_type TEXT NOT NULL,
            doc_number TEXT,
            expiry_date TEXT,
            notes TEXT,
            updated_at TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS finance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            date TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS health(
            user_id INTEGER PRIMARY KEY,
            insurance_provider TEXT,
            insurance_number TEXT,
            blood_group TEXT,
            allergies TEXT,
            emergency_contact TEXT,
            clinic TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS career(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            item_type TEXT NOT NULL,
            title TEXT NOT NULL,
            status TEXT,
            date TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )"""
    )

    conn.commit()
    conn.close()


def register():
    print("\n--- CREATE ACCOUNT ---")
    username = input("Choose username: ").strip()
    password = getpass.getpass("Choose password: ")
    confirm = getpass.getpass("Confirm password: ")

    if password != confirm:
        print("Passwords do not match!")
        return None
    if len(password) < 6:
        print("Password must be at least 6 characters.")
        return None

    salt, pwd_hash = hash_password(password)
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    try:
        cur.execute(
            """INSERT INTO users
               (username, salt, password_hash, created_at)
               VALUES (?, ?, ?, ?)""",
            (username, salt, pwd_hash, datetime.now().isoformat()),
        )
        user_id = cur.lastrowid
        cur.execute("INSERT INTO profile (user_id) VALUES (?)", (user_id,))
        cur.execute("INSERT INTO health (user_id) VALUES (?)", (user_id,))
        conn.commit()
        print("Account created successfully!")
        return user_id
    except sqlite3.IntegrityError:
        print("Username already exists!")
        return None
    finally:
        conn.close()


def login():
    print("\n--- LOGIN ---")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(
        "SELECT id, salt, password_hash FROM users WHERE username = ?",
        (username,),
    )
    row = cur.fetchone()
    conn.close()

    if row and verify_password(password, row[1], row[2]):
        print(f"Welcome back, {username}")
        return row[0]

    print("Invalid username or password!")
    return None


def update_profile(user_id):
    print("\n--- UPDATE PROFILE/ACADEMIC ---")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    data = (
        input("Full name: "),
        input("Student ID: "),
        input("University ID: "),
        input("Program (e.g. BSc Electrical Engineering): "),
        input("Year of study: "),
        input("Email: "),
        input("Phone: "),
        user_id,
    )
    cur.execute(
        """UPDATE profile SET
           full_name = ?, student_id = ?, university_id = ?, program = ?,
           year_of_study = ?, email = ?, phone = ?
           WHERE user_id = ?""",
        data,
    )
    conn.commit()
    conn.close()
    print("Profile updated!")


def add_document(user_id):
    print("\n--- ADD/UPDATE DOCUMENT ---")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    doc_type = input("Document type (NIDA/admission/NHIF/receipt): ")
    number = input("Document number: ")
    expiry_date = input("Expiry date (YYYY-MM-DD or -): ")
    notes = input("Notes/file location: ")
    cur.execute(
        """INSERT INTO documents
           (user_id, doc_type, doc_number, expiry_date, notes, updated_at)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (
            user_id,
            doc_type,
            number,
            expiry_date,
            notes,
            datetime.now().isoformat(),
        ),
    )
    conn.commit()
    conn.close()
    print("Document saved!")


def add_finance(user_id):
    print("\n--- ADD FINANCE RECORD ---")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    category = input("Category: ")
    try:
        amount = float(input("Amount (Tsh): "))
    except ValueError:
        conn.close()
        print("Amount must be a valid number.")
        return
    description = input("Description: ")
    cur.execute(
        """INSERT INTO finance
           (user_id, category, amount, description, date)
           VALUES (?, ?, ?, ?, ?)""",
        (
            user_id,
            category,
            amount,
            description,
            datetime.now().date().isoformat(),
        ),
    )
    conn.commit()
    conn.close()
    print("Finance record saved.")


def view_all(user_id):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    print("=== YOUR ESSENTIALS ===")

    cur.execute("SELECT * FROM profile WHERE user_id = ?", (user_id,))
    print("[PROFILE]", cur.fetchone())

    cur.execute(
        """SELECT doc_type, doc_number, expiry_date, notes
           FROM documents WHERE user_id = ?""",
        (user_id,),
    )
    print("[DOCUMENTS]")
    for record in cur.fetchall():
        print("-", record)

    cur.execute(
        """SELECT category, amount, description, date
           FROM finance WHERE user_id = ?""",
        (user_id,),
    )
    print("[FINANCE]")
    for record in cur.fetchall():
        print("-", record)

    cur.execute("SELECT * FROM health WHERE user_id = ?", (user_id,))
    print("[HEALTH]", cur.fetchone())

    cur.execute(
        "SELECT item_type, title, status FROM career WHERE user_id = ?",
        (user_id,),
    )
    print("[CAREER]")
    for record in cur.fetchall():
        print("-", record)

    conn.close()


def add_career(user_id):
    print("\n--- ADD CAREER ITEM ---")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    item_type = input("Type (skill/internship/certificate): ")
    title = input("Title (e.g. Python or MATLAB): ")
    status = input("Status (learning/done/applied): ")
    cur.execute(
        """INSERT INTO career
           (user_id, item_type, title, status, date)
           VALUES (?, ?, ?, ?, ?)""",
        (
            user_id,
            item_type,
            title,
            status,
            datetime.now().date().isoformat(),
        ),
    )
    conn.commit()
    conn.close()
    print("Career item saved!")


def update_health(user_id):
    print("\n--- UPDATE HEALTH ---")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    data = (
        input("Insurance provider (NHIF): "),
        input("Insurance number: "),
        input("Blood group: "),
        input("Allergies: "),
        input("Emergency contact: "),
        input("Nearest clinic/hospital: "),
        user_id,
    )
    cur.execute(
        """UPDATE health SET
           insurance_provider = ?, insurance_number = ?, blood_group = ?,
           allergies = ?, emergency_contact = ?, clinic = ?
           WHERE user_id = ?""",
        data,
    )
    conn.commit()
    conn.close()
    print("Health updated.")


def dashboard(user_id):
    while True:
        print("\n--- DASHBOARD ---")
        print("1. Update profile")
        print("2. Add document")
        print("3. Add finance record")
        print("4. Update health info")
        print("5. Add career/skills")
        print("6. View all my info")
        print("7. Logout")

        choice = input("Choose: ").strip()
        if choice == "1":
            update_profile(user_id)
        elif choice == "2":
            add_document(user_id)
        elif choice == "3":
            add_finance(user_id)
        elif choice == "4":
            update_health(user_id)
        elif choice == "5":
            add_career(user_id)
        elif choice == "6":
            view_all(user_id)
        elif choice == "7":
            break
        else:
            print("Invalid choice!")


def main():
    init_db()
    print("=== STUDENT ESSENTIAL VAULT ===")
    while True:
        print("\n1. Register | 2. Login | 3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            user_id = register()
            if user_id:
                dashboard(user_id)
        elif choice == "2":
            user_id = login()
            if user_id:
                dashboard(user_id)
        elif choice == "3":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
