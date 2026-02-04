from pathlib import Path
from flask import current_app
from .connection import get_db

def init_db():
    db_path = Path(current_app.config["DB_PATH"])
    db_path.parent.mkdir(parents=True, exist_ok=True)

    db = get_db()
    schema_file = Path(__file__).with_name("schema.sql")
    db.executescript(schema_file.read_text(encoding="utf-8"))
    db.commit()
