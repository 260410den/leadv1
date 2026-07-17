import sqlite3

DB_NAME = "company.db"


def connect_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS perusahaan(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT UNIQUE,
        website TEXT,
        email TEXT,
        telepon TEXT,
        alamat TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def company_exists(nama):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM perusahaan WHERE nama=?",
        (nama,)
    )

    data = cursor.fetchone()

    conn.close()

    return data is not None


def insert_company(
    nama,
    website,
    email,
    telepon,
    alamat
):

    if company_exists(nama):
        return False

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO perusahaan(
        nama,
        website,
        email,
        telepon,
        alamat
    )
    VALUES(?,?,?,?,?)
    """,(
        nama,
        website,
        email,
        telepon,
        alamat
    ))

    conn.commit()
    conn.close()

    return True


def get_all_company():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM perusahaan
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def total_company():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM perusahaan
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


if __name__ == "__main__":

    create_table()

    print("Database berhasil dibuat.")