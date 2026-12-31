
import sqlite3
import os

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "api_monitor.db"
)

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS api_logs (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            api_name TEXT NOT NULL,

            url TEXT NOT NULL,

            status_code INTEGER,

            response_time REAL,

            success INTEGER,

            error TEXT,

            checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()
    conn.close()


def save_log(api_name, url, status_code,
             response_time, success, error):

    conn = get_connection()

    conn.execute("""
        INSERT INTO api_logs
        (api_name, url, status_code,
         response_time, success, error)

        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        api_name,
        url,
        status_code,
        response_time,
        success,
        error
    ))

    conn.commit()
    conn.close()


def get_all_logs():

    conn = get_connection()

    logs = conn.execute("""
        SELECT * FROM api_logs
        ORDER BY id DESC
        LIMIT 100
    """).fetchall()

    conn.close()

    return logs


def get_statistics():

    conn = get_connection()

    stats = conn.execute("""
        SELECT

        COUNT(*) AS total_requests,

        SUM(CASE WHEN success = 1
        THEN 1 ELSE 0 END) AS successful_requests,

        SUM(CASE WHEN success = 0
        THEN 1 ELSE 0 END) AS failed_requests,

        ROUND(AVG(response_time), 2)
        AS average_response_time

        FROM api_logs
    """).fetchone()

    conn.close()

    return dict(stats)
