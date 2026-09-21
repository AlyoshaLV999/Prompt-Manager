"""SQLite persistence for prompts and remembered placeholder values."""

from __future__ import annotations

import sqlite3
import threading
from collections.abc import Iterable
from datetime import UTC, datetime
from pathlib import Path

from .models import Prompt


def utc_now() -> str:
    """Return a sortable UTC timestamp in ISO-8601 format."""

    return datetime.now(UTC).isoformat(timespec="seconds")


class StorageError(RuntimeError):
    """Raised when the local database cannot complete an operation."""


class PromptRepository:
    """Thread-safe repository backed by a local SQLite database."""

    def __init__(self, database_path: Path) -> None:
        self.database_path = database_path
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        try:
            self._connection = sqlite3.connect(self.database_path)
            self._connection.row_factory = sqlite3.Row
            self._connection.execute("PRAGMA foreign_keys = ON")
            self._connection.execute("PRAGMA journal_mode = WAL")
            self._initialize_schema()
        except sqlite3.Error as exc:
            raise StorageError(f"无法打开提示词数据库: {self.database_path}") from exc

    def _initialize_schema(self) -> None:
        with self._connection:
            self._connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS prompts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS placeholder_values (
                    prompt_id INTEGER NOT NULL,
                    placeholder_title TEXT NOT NULL,
                    value TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (prompt_id, placeholder_title),
                    FOREIGN KEY (prompt_id) REFERENCES prompts(id) ON DELETE CASCADE
                );
                CREATE INDEX IF NOT EXISTS idx_prompts_updated_at
                    ON prompts(updated_at DESC);
                """
            )

    def list_prompts(self) -> list[Prompt]:
        """Return prompts ordered by most recently updated, then name."""

        with self._lock:
            rows = self._connection.execute(
                "SELECT id, name, content, created_at, updated_at "
                "FROM prompts ORDER BY updated_at DESC, name COLLATE NOCASE"
            ).fetchall()
        return [self._row_to_prompt(row) for row in rows]

    def get_prompt(self, prompt_id: int) -> Prompt | None:
        """Return one prompt or ``None`` when its id no longer exists."""

        with self._lock:
            row = self._connection.execute(
                "SELECT id, name, content, created_at, updated_at FROM prompts WHERE id = ?",
                (prompt_id,),
            ).fetchone()
        return self._row_to_prompt(row) if row else None

    def create_prompt(self, name: str, content: str) -> Prompt:
        """Create and return a prompt, preserving the database error context."""

        now = utc_now()
        try:
            with self._lock, self._connection:
                cursor = self._connection.execute(
                    "INSERT INTO prompts(name, content, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?)",
                    (name, content, now, now),
                )
                prompt_id = int(cursor.lastrowid)
        except sqlite3.IntegrityError as exc:
            raise StorageError("提示词名称已存在") from exc
        except sqlite3.Error as exc:
            raise StorageError("创建提示词失败") from exc
        prompt = self.get_prompt(prompt_id)
        if prompt is None:
            raise StorageError("创建提示词后无法读取记录")
        return prompt

    def update_prompt(self, prompt_id: int, name: str, content: str) -> Prompt:
        """Update a prompt and return its new state."""

        now = utc_now()
        try:
            with self._lock, self._connection:
                cursor = self._connection.execute(
                    "UPDATE prompts SET name = ?, content = ?, updated_at = ? WHERE id = ?",
                    (name, content, now, prompt_id),
                )
                if cursor.rowcount == 0:
                    raise StorageError("要修改的提示词不存在")
        except StorageError:
            raise
        except sqlite3.IntegrityError as exc:
            raise StorageError("提示词名称已存在") from exc
        except sqlite3.Error as exc:
            raise StorageError("修改提示词失败") from exc
        prompt = self.get_prompt(prompt_id)
        if prompt is None:
            raise StorageError("修改提示词后无法读取记录")
        return prompt

    def delete_prompt(self, prompt_id: int) -> None:
        """Delete a prompt and its remembered placeholder values."""

        try:
            with self._lock, self._connection:
                self._connection.execute("DELETE FROM prompts WHERE id = ?", (prompt_id,))
        except sqlite3.Error as exc:
            raise StorageError("删除提示词失败") from exc

    def get_placeholder_values(self, prompt_id: int) -> dict[str, str]:
        """Return all remembered placeholder values for one prompt."""

        with self._lock:
            rows = self._connection.execute(
                "SELECT placeholder_title, value FROM placeholder_values WHERE prompt_id = ?",
                (prompt_id,),
            ).fetchall()
        return {str(row["placeholder_title"]): str(row["value"]) for row in rows}

    def save_placeholder_values(self, prompt_id: int, values: Iterable[tuple[str, str]]) -> None:
        """Upsert the supplied values without deleting older titles.

        Keeping values that are temporarily removed from a prompt allows a
        later edit to restore the same placeholder without losing its history.
        """

        now = utc_now()
        rows = [(prompt_id, title, value, now) for title, value in values]
        try:
            with self._lock, self._connection:
                self._connection.executemany(
                    "INSERT INTO placeholder_values(prompt_id, placeholder_title, value, updated_at) "
                    "VALUES (?, ?, ?, ?) "
                    "ON CONFLICT(prompt_id, placeholder_title) DO UPDATE SET "
                    "value = excluded.value, updated_at = excluded.updated_at",
                    rows,
                )
        except sqlite3.Error as exc:
            raise StorageError("保存占位符输入失败") from exc

    def close(self) -> None:
        """Close the SQLite connection; safe to call more than once."""

        with self._lock:
            if getattr(self, "_connection", None) is not None:
                self._connection.close()
                self._connection = None  # type: ignore[assignment]

    @staticmethod
    def _row_to_prompt(row: sqlite3.Row) -> Prompt:
        return Prompt(
            id=int(row["id"]),
            name=str(row["name"]),
            content=str(row["content"]),
            created_at=str(row["created_at"]),
            updated_at=str(row["updated_at"]),
        )
