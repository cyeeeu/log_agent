from dataclasses import dataclass
from datetime import date, datetime
from typing import Iterable, List, Optional

from .db import connect


@dataclass(frozen=True)
class Todo:
    id: int
    title: str
    priority: str
    domain: str
    status: str
    due_date: str
    created_at: str
    completed_at: Optional[str]


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def _today() -> str:
    return date.today().isoformat()


def _rows_to_todos(rows: Iterable[object]) -> List[Todo]:
    return [Todo(**dict(row)) for row in rows]


def add_todo(title: str, priority: str = "P2", domain: str = "General") -> Todo:
    now = _now()
    today = _today()
    with connect() as conn:
        cursor = conn.execute(
            """
            INSERT INTO todos (title, priority, domain, due_date, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (title, priority, domain, today, now),
        )
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
    return Todo(**dict(row))


def list_todos() -> List[Todo]:
    with connect() as conn:
        rows = conn.execute(
            """
            SELECT * FROM todos
            ORDER BY
                status = 'done',
                due_date ASC,
                CASE priority WHEN 'P0' THEN 0 WHEN 'P1' THEN 1 WHEN 'P2' THEN 2 ELSE 3 END,
                id ASC
            """
        ).fetchall()
    return _rows_to_todos(rows)


def today_todos() -> List[Todo]:
    with connect() as conn:
        rows = conn.execute(
            """
            SELECT * FROM todos
            WHERE status = 'open' AND due_date = ?
            ORDER BY
                CASE priority WHEN 'P0' THEN 0 WHEN 'P1' THEN 1 WHEN 'P2' THEN 2 ELSE 3 END,
                id ASC
            """,
            (_today(),),
        ).fetchall()
    return _rows_to_todos(rows)


def complete_todo(todo_id: int) -> Optional[Todo]:
    with connect() as conn:
        conn.execute(
            """
            UPDATE todos
            SET status = 'done', completed_at = ?
            WHERE id = ? AND status != 'done'
            """,
            (_now(), todo_id),
        )
        row = conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
    return Todo(**dict(row)) if row else None


def rollover_todos() -> List[Todo]:
    today = _today()
    with connect() as conn:
        rows = conn.execute(
            """
            SELECT * FROM todos
            WHERE status = 'open' AND due_date < ?
            ORDER BY due_date ASC, id ASC
            """,
            (today,),
        ).fetchall()
        ids = [row["id"] for row in rows]
        if ids:
            placeholders = ",".join("?" for _ in ids)
            conn.execute(
                f"UPDATE todos SET due_date = ? WHERE id IN ({placeholders})",
                (today, *ids),
            )
            rows = conn.execute(
                f"SELECT * FROM todos WHERE id IN ({placeholders}) ORDER BY id ASC",
                ids,
            ).fetchall()
    return _rows_to_todos(rows)
