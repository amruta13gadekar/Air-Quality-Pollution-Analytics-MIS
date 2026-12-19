
"""Database connection. Settings come from the .env file."""
import os
from pathlib import Path
import mysql.connector

# Read settings from .env
env_file = Path(__file__).resolve().parent / '.env'
if env_file.exists():
    for line in env_file.read_text(encoding='utf-8-sig').splitlines():
        if '=' in line and not line.startswith('#'):
            name, value = line.split('=', 1)
            os.environ.setdefault(name.strip(), value.strip())


def connect():
    """Create a new MySQL connection."""
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', '3306')),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database=os.getenv('DB_NAME', 'air_quality_mis')
    )


def query(sql, params=(), one=False):
    """Run a SELECT and return dictionary rows."""
    conn = connect()
    cur = None
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        rows = cur.fetchall()

        if one:
            return rows[0] if rows else None
        return rows

    finally:
        if cur is not None:
            cur.close()
        conn.close()


def run_steps(steps):
    """Run INSERT / UPDATE statements together."""
    conn = connect()
    cur = None
    try:
        cur = conn.cursor()
        ids = []

        for sql, values in steps:
            cur.execute(sql, values)
            ids.append(cur.lastrowid)

        conn.commit()
        return ids

    except Exception:
        conn.rollback()
        raise

    finally:
        if cur is not None:
            cur.close()
        conn.close()
