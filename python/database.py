import db_config
import mysql.connector


def db_connection():
    return mysql.connector.connect(
        host=db_config.DB_HOST,
        user=db_config.DB_USER,
        password=db_config.DB_PASSWORD,
        database=db_config.DB_NAME,
    )


def run_query(query, params=()):
    conn = db_connection()
    if conn is None:
        print("Database connection failed.")
        return []

    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return rows


def run_change(query, params=()):
    conn = db_connection()
    if conn is None:
        return False

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except mysql.connector.error as e:
        print("Database error:", e)
        conn.close()
        return False


def run_transaction(statements):
    conn = db_connection()
    if conn is None:
        return False

    try:
        cursor = conn.cursor()
        for query, params in statements:
            cursor.execute(query, params)
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except mysql.connector.Error as e:
        print("Database error:", e)
        conn.rollback()
        conn.close()
        return False
