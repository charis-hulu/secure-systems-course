from datetime import datetime
from ...db.connection import get_db

def create_task(owner_id: int, title: str, body: str):
    db = get_db()
    db.execute(
        "INSERT INTO tasks (owner_id, title, body, created_at) VALUES (?, ?, ?, ?)",
        (owner_id, title, body, datetime.utcnow().isoformat()),
    )
    db.commit()

def list_tasks():
    db = get_db()
    rows = db.execute(
        """
        SELECT t.id, t.title, t.body, t.created_at, u.username AS owner_username, t.owner_id
        FROM tasks t JOIN users u ON t.owner_id = u.id
        ORDER BY t.id DESC
        """
    ).fetchall()
    return [dict(r) for r in rows]

def get_task_by_id(task_id: int):
    db = get_db()
    row = db.execute(
        """
        SELECT t.id, t.title, t.body, t.created_at, t.owner_id, u.username AS owner_username
        FROM tasks t JOIN users u ON t.owner_id = u.id
        WHERE t.id = ?
        """,
        (task_id,),
    ).fetchone()
    return dict(row) if row else None
