"""Parsing and rendering of prompt placeholders.

The placeholder syntax is intentionally narrow so that ordinary Markdown
text is not accidentally interpreted as an input field.
"""

from __future__ import annotations

import re
from collections.abc import Mapping


PLACEHOLDER_PATTERN = re.compile(r"=====REPLACE:\s*([^=\n]+?)\s*=====")
MAX_PLACEHOLDER_TITLE_LENGTH = 100


class PlaceholderError(ValueError):
    """Raised when a prompt contains an invalid placeholder definition."""


def extract_placeholders(content: str) -> list[str]:
    """Return unique placeholder titles in first-seen order.

    :param content: Markdown prompt text to inspect.
    :return: Unique, trimmed placeholder titles.
    :raises PlaceholderError: If a title is empty or too long.
    """

    titles: list[str] = []
    seen: set[str] = set()
    for match in PLACEHOLDER_PATTERN.finditer(content):
        title = match.group(1).strip()
        if not title:
            raise PlaceholderError("占位符标题不能为空")
        if len(title) > MAX_PLACEHOLDER_TITLE_LENGTH:
            raise PlaceholderError(
                f"占位符标题不能超过 {MAX_PLACEHOLDER_TITLE_LENGTH} 个字符"
            )
        if title not in seen:
            titles.append(title)
            seen.add(title)
    return titles


def render_prompt(content: str, values: Mapping[str, str]) -> str:
    """Replace known placeholders and preserve values for unknown ones.

    Missing values deliberately leave the original marker intact. This makes
    quick-copy safe: a prompt that has never been filled cannot silently lose
    information.
    """

    def replace(match: re.Match[str]) -> str:
        title = match.group(1).strip()
        return values[title] if title in values else match.group(0)

    return PLACEHOLDER_PATTERN.sub(replace, content)
