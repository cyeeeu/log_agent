import os
import sqlite3
from pathlib import Path
from typing import Optional


SCHEMA = """
CREATE TABLE IF NOT EXISTS todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'P2',
    domain TEXT NOT NULL DEFAULT 'General',
    status TEXT NOT NULL DEFAULT 'open',
    due_date TEXT NOT NULL,
    created_at TEXT NOT NULL,
    completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_todos_status_due_date
ON todos(status, due_date);
"""


def db_path() -> Path:
    configured = os.environ.get("LOG_AGENT_DB")
    if configured:
        return Path(configured).expanduser()
    return Path.home() / ".log_agent" / "log_agent.sqlite3"


def connect(path: Optional[Path] = None) -> sqlite3.Connection:
    path = path or db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
