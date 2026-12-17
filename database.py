import sqlite3


def create_database():

    conn = sqlite3.connect("blood_bank.db")
    cursor = conn.cursor()

    # ==========================================
    # DONORS TABLE
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donors (
            donor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            blood_group TEXT NOT NULL,
            phone TEXT,
            city TEXT,
            last_donation_date TEXT,
            available INTEGER DEFAULT 1
        )
    """)

    # ==========================================
    # INVENTORY TABLE
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            blood_group TEXT PRIMARY KEY,
            units INTEGER DEFAULT 0,
            minimum_stock INTEGER DEFAULT 5
        )
    """)

    blood_groups = [
        "A+", "A-", "B+", "B-",
        "AB+", "AB-", "O+", "O-"
    ]

    for group in blood_groups:

        cursor.execute("""
            INSERT OR IGNORE INTO inventory
            (blood_group, units, minimum_stock)
            VALUES (?, 0, 5)
        """, (group,))

    # ==========================================
    # BLOOD REQUESTS TABLE
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blood_requests (
            request_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            units_required INTEGER NOT NULL,
            hospital TEXT NOT NULL,
            city TEXT NOT NULL,
            urgency TEXT NOT NULL,
            request_date TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)

    # ==========================================
    # BLOOD UNITS TABLE
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blood_units (
            unit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            blood_group TEXT NOT NULL,
            collection_date TEXT NOT NULL,
            expiry_date TEXT NOT NULL,
            status TEXT DEFAULT 'Available'
        )
    """)

    # ==========================================
    # SAVE DATABASE
    # ==========================================

    conn.commit()
    conn.close()


if __name__ == "__main__":

    create_database()

    print("Database created successfully!")