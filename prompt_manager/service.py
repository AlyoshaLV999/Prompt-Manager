"""Application use cases and validation around the storage layer."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from .models import Prompt
from .placeholders import PlaceholderError, extract_placeholders, render_prompt
from .storage import PromptRepository, StorageError


class ValidationError(ValueError):
    """Raised when user input violates a prompt contract."""


class PromptService:
    """Coordinate validation, persistence, placeholder parsing, and rendering."""

    MAX_NAME_LENGTH = 200
    MAX_CONTENT_LENGTH = 2_000_000

    def __init__(self, repository: PromptRepository) -> None:
        self.repository = repository

    def list_prompts(self) -> list[Prompt]:
        """Return all stored prompts."""

        return self.repository.list_prompts()

    def get_prompt(self, prompt_id: int) -> Prompt | None:
        """Return a prompt by id."""

        return self.repository.get_prompt(prompt_id)

    def create_prompt(self, name: str, content: str) -> Prompt:
        """Validate and create a prompt."""

        clean_name, clean_content = self._validate_prompt(name, content)
        try:
            return self.repository.create_prompt(clean_name, clean_content)
        except StorageError as exc:
            raise ValidationError(str(exc)) from exc

    def update_prompt(self, prompt_id: int, name: str, content: str) -> Prompt:
        """Validate and update a prompt."""

        clean_name, clean_content = self._validate_prompt(name, content)
        try:
            return self.repository.update_prompt(prompt_id, clean_name, clean_content)
        except StorageError as exc:
            raise ValidationError(str(exc)) from exc

    def delete_prompt(self, prompt_id: int) -> None:
        """Delete one prompt and its remembered values."""

        self.repository.delete_prompt(prompt_id)

    def placeholders_for(self, prompt: Prompt) -> list[str]:
        """Return the ordered unique placeholders in a prompt."""

        try:
            return extract_placeholders(prompt.content)
        except PlaceholderError as exc:
            raise ValidationError(str(exc)) from exc

    def remembered_values(self, prompt_id: int) -> dict[str, str]:
        """Return persistent values previously entered for a prompt."""

        return self.repository.get_placeholder_values(prompt_id)

    def save_values(self, prompt_id: int, values: Mapping[str, str]) -> None:
        """Persist the current input values for future use."""

        self.repository.save_placeholder_values(prompt_id, values.items())

    def render(self, prompt: Prompt, values: Mapping[str, str]) -> str:
        """Render a prompt with supplied values, preserving missing markers."""

        return render_prompt(prompt.content, values)

    def _validate_prompt(self, name: str, content: str) -> tuple[str, str]:
        clean_name = name.strip()
        if not clean_name:
            raise ValidationError("提示词名称不能为空")
        if len(clean_name) > self.MAX_NAME_LENGTH:
            raise ValidationError(f"提示词名称不能超过 {self.MAX_NAME_LENGTH} 个字符")
        if not isinstance(content, str) or not content.strip():
            raise ValidationError("提示词内容不能为空")
        if len(content) > self.MAX_CONTENT_LENGTH:
            raise ValidationError("提示词内容过长，不能超过 2,000,000 个字符")
        try:
            extract_placeholders(content)
        except PlaceholderError as exc:
            raise ValidationError(str(exc)) from exc
        return clean_name, content


def default_data_directory() -> Path:
    """Return the platform-appropriate persistent application data directory."""

    import os
    import sys

    override = os.environ.get("PROMPT_MANAGER_DATA_DIR")
    if override:
        return Path(override).expanduser()
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
        return base / "PromptManager"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "PromptManager"
    return Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")) / "prompt-manager"
