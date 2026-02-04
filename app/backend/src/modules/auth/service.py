from datetime import datetime
from ...db.connection import get_db

def create_user(username: str, password: str):
    db = get_db()
    # WEEK 1: password disimpan plaintext
    db.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    db.commit()

def verify_user(username: str, password: str):
    db = get_db()
    row = db.execute("SELECT id, username, password FROM users WHERE username = ?", (username,)).fetchone()
    if not row:
        return None
    if row["password"] != password:
        return None
    return {"id": row["id"], "username": row["username"]}

def get_user_by_id(user_id: int):
    db = get_db()
    row = db.execute("SELECT id, username FROM users WHERE id = ?", (user_id,)).fetchone()
    return dict(row) if row else None
