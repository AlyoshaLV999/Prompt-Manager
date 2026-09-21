"""Domain models used by the prompt manager."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Prompt:
    """A named Markdown prompt stored by the application."""

    id: int
    name: str
    content: str
    created_at: str
    updated_at: str
