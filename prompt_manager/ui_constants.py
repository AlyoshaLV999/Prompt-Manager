"""Shared constants for the desktop interface."""

from __future__ import annotations

from PySide6.QtCore import Qt

from .ui_theme import LIGHT_PALETTE, build_app_stylesheet

APP_STYLESHEET = build_app_stylesheet(LIGHT_PALETTE)

DEFAULT_SHORTCUTS = {
    "insert_replace": "Ctrl+Alt+R",
    "insert_import": "Ctrl+Alt+I",
    "settings": "Ctrl+,",
    "find": "Ctrl+F",
    "replace": "Ctrl+R",
    "expand_selection": "Ctrl+W",
    "copy_line": "Ctrl+C",
    "cut_line": "Ctrl+X",
    "move_line_up": "Alt+Shift+Up",
    "move_line_down": "Alt+Shift+Down",
    "fold_section": "Ctrl+-",
    "unfold_section": "Ctrl++",
    "unfold_section_recursive": "Ctrl+Alt++",
    "expand_all": "Ctrl+Shift++",
    "collapse_all": "Ctrl+Shift+-",
    "rename_row_item": "F2",
}
SHORTCUT_LABELS = {
    "insert_replace": "插入替换占位符",
    "insert_import": "插入导入占位符",
    "settings": "打开设置",
    "find": "查找",
    "replace": "查找和替换",
    "expand_selection": "扩展选区",
    "copy_line": "复制整行（无选区时）",
    "cut_line": "剪切整行（无选区时）",
    "move_line_up": "上移当前行",
    "move_line_down": "下移当前行",
    "fold_section": "折叠当前段落",
    "unfold_section": "展开当前段落",
    "unfold_section_recursive": "递归展开当前段落",
    "expand_all": "展开全部段落",
    "collapse_all": "折叠全部段落",
    "rename_row_item": "重命名条目",
}
DEFAULT_ITEM_NAME_MAX_LENGTH = 10
DEFAULT_NEW_PROMPT_NAME = "新建提示词"
DEFAULT_NEW_PROMPT_CONTENT = "# 新建提示词\n"

PROMPT_ID_ROLE = Qt.ItemDataRole.UserRole
ITEM_TYPE_ROLE = Qt.ItemDataRole.UserRole + 1
ITEM_PROMPT = "prompt"
ITEM_GROUP = "group"
ITEM_SECTION = "section"