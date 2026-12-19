"""Semantic light/dark design tokens, QPalette, QSS, and Markdown preview CSS."""

from __future__ import annotations

import sys
from dataclasses import dataclass

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QPalette
from PySide6.QtWidgets import QApplication


@dataclass(frozen=True)
class ThemePalette:
    """Single source of truth for interface and Markdown syntax colors."""

    is_dark: bool

    # Surfaces
    window_bg: str
    sidebar_bg: str
    canvas_bg: str
    elevated_bg: str
    surface_subtle: str
    surface_hover: str
    surface_pressed: str
    input_bg: str
    segmented_track: str
    segmented_active: str

    # Borders & dividers
    separator: str
    border: str
    border_strong: str

    # Text
    label: str
    label_secondary: str
    label_tertiary: str
    placeholder: str
    disabled_text: str

    # Accent
    accent: str
    accent_fill: str
    accent_fill_hover: str
    accent_fill_pressed: str
    accent_text: str
    accent_soft_bg: str
    accent_soft_border: str

    # Semantic status
    danger_text: str
    danger_bg: str
    danger_hover: str
    danger_border: str
    warning_bg: str
    warning_border: str
    warning_text: str
    pin_bg: str
    pin_text: str
    success_dot: str

    # Agent transcript roles
    user_bg: str
    user_border: str
    assistant_bg: str
    assistant_border: str
    tool_bg: str
    tool_border: str
    system_bg: str
    system_border: str

    # Editor highlights & folding
    search_match: str
    search_current: str
    search_current_text: str
    fold_bg: str
    fold_fg: str

    # Markdown syntax highlighting
    md_heading: str
    md_heading_marker: str
    md_strong: str
    md_emphasis: str
    md_strikethrough: str
    md_code: str
    md_code_bg: str
    md_fence: str
    md_marker: str
    md_quote: str
    md_link: str
    md_link_dest: str
    md_html_tag: str
    md_escape: str
    md_rule: str
    md_table: str


LIGHT_PALETTE = ThemePalette(
    is_dark=False,
    window_bg="#f5f5f7",
    sidebar_bg="#f5f5f7",
    canvas_bg="#ffffff",
    elevated_bg="#ffffff",
    surface_subtle="#eceef2",
    surface_hover="#e5e7ec",
    surface_pressed="#dadde5",
    input_bg="#ffffff",
    segmented_track="#e7e8ed",
    segmented_active="#ffffff",
    separator="#d8dce3",
    border="#cfd5df",
    border_strong="#b8c0ce",
    label="#1d1d1f",
    label_secondary="#515157",
    label_tertiary="#636369",
    placeholder="#636369",
    disabled_text="#76767e",
    accent="#007aff",
    accent_fill="#0066d6",
    accent_fill_hover="#0057ba",
    accent_fill_pressed="#00499e",
    accent_text="#0058bd",
    accent_soft_bg="#e5f0ff",
    accent_soft_border="#b3d1ff",
    danger_text="#c41e3a",
    danger_bg="#fff1f2",
    danger_hover="#ffe2e5",
    danger_border="#f4b6be",
    warning_bg="#fffbeb",
    warning_border="#f3d08a",
    warning_text="#8a5300",
    pin_bg="#fef3c7",
    pin_text="#8a5300",
    success_dot="#1e824c",
    user_bg="#f0f6ff",
    user_border="#bfd9ff",
    assistant_bg="#ffffff",
    assistant_border="#e2e5ec",
    tool_bg="#f7f8fa",
    tool_border="#e2e5ec",
    system_bg="#fffaf0",
    system_border="#ecd7a8",
    search_match="#fef08a",
    search_current="#fbbf24",
    search_current_text="#1d1d1f",
    fold_bg="#eceef3",
    fold_fg="#3f4450",
    md_heading="#004eb3",
    md_heading_marker="#3d6cb8",
    md_strong="#9a2456",
    md_emphasis="#8d2d5c",
    md_strikethrough="#636369",
    md_code="#0d6e57",
    md_code_bg="#eff7f4",
    md_fence="#2d6a5a",
    md_marker="#a84b00",
    md_quote="#3f6a56",
    md_link="#0058bd",
    md_link_dest="#5c6678",
    md_html_tag="#0a6685",
    md_escape="#8a5a10",
    md_rule="#6e7687",
    md_table="#6e7687",
)

DARK_PALETTE = ThemePalette(
    is_dark=True,
    window_bg="#1c1c1e",
    sidebar_bg="#1f1f22",
    canvas_bg="#161618",
    elevated_bg="#242428",
    surface_subtle="#2c2c30",
    surface_hover="#35353a",
    surface_pressed="#404046",
    input_bg="#1e1e21",
    segmented_track="#2a2a2e",
    segmented_active="#3a3a40",
    separator="#323238",
    border="#3c3c44",
    border_strong="#52525c",
    label="#f5f5f7",
    label_secondary="#aeaeb2",
    label_tertiary="#8e8e93",
    placeholder="#8e8e93",
    disabled_text="#6e6e73",
    accent="#0a84ff",
    accent_fill="#0a74e0",
    accent_fill_hover="#1a82ec",
    accent_fill_pressed="#0761bf",
    accent_text="#54a8ff",
    accent_soft_bg="#1e334d",
    accent_soft_border="#2e5380",
    danger_text="#ff6b7a",
    danger_bg="#3b1d22",
    danger_hover="#4d242b",
    danger_border="#6e323c",
    warning_bg="#332814",
    warning_border="#664f21",
    warning_text="#ffd166",
    pin_bg="#3a2e14",
    pin_text="#ffd166",
    success_dot="#34c759",
    user_bg="#1b2b40",
    user_border="#2b486e",
    assistant_bg="#202024",
    assistant_border="#34343c",
    tool_bg="#1b1b1e",
    tool_border="#2e2e34",
    system_bg="#2e2618",
    system_border="#594726",
    search_match="#4a3d14",
    search_current="#d97706",
    search_current_text="#161618",
    fold_bg="#2a2d34",
    fold_fg="#c7cbd4",
    md_heading="#70b7ff",
    md_heading_marker="#8cb9f2",
    md_strong="#ff80b0",
    md_emphasis="#f28cb6",
    md_strikethrough="#98989f",
    md_code="#5ce0be",
    md_code_bg="#1b2c29",
    md_fence="#74c9b2",
    md_marker="#ffb35c",
    md_quote="#8cd4b0",
    md_link="#54a8ff",
    md_link_dest="#98a2b3",
    md_html_tag="#66c2e0",
    md_escape="#e8b86d",
    md_rule="#8e95a6",
    md_table="#8e95a6",
)


def resolve_palette(app: QApplication | None = None) -> ThemePalette:
    """Return the theme matching the operating system color scheme."""

    instance = app if app is not None else QApplication.instance()
    if isinstance(instance, QApplication):
        hints = instance.styleHints()
        if hints is not None and hints.colorScheme() == Qt.ColorScheme.Dark:
            return DARK_PALETTE
    return LIGHT_PALETTE


def apply_app_font(app: QApplication) -> None:
    """Install a legible platform-appropriate UI font at the desktop baseline."""

    font = QFont()
    if sys.platform == "darwin":
        font.setFamilies(["SF Pro Text", "PingFang SC", "Helvetica Neue", "sans-serif"])
        font.setPointSize(13)
    elif sys.platform == "win32":
        font.setFamilies(["Segoe UI", "Microsoft YaHei UI", "sans-serif"])
        font.setPointSize(10)
    else:
        font.setFamilies(["Inter", "Noto Sans CJK SC", "sans-serif"])
        font.setPointSize(10)
    font.setWeight(QFont.Weight.Normal)
    app.setFont(font)


def build_qt_palette(theme: ThemePalette) -> QPalette:
    """Build a native-consistent QPalette for widgets and system dialogs."""

    palette = QPalette()
    window_bg = QColor(theme.window_bg)
    canvas_bg = QColor(theme.canvas_bg)
    sidebar_bg = QColor(theme.sidebar_bg)
    label = QColor(theme.label)
    disabled = QColor(theme.disabled_text)
    accent = QColor(theme.accent_fill)
    button_bg = QColor(theme.surface_subtle)
    placeholder = QColor(theme.placeholder)
    separator = QColor(theme.separator)

    palette.setColor(QPalette.ColorRole.Window, window_bg)
    palette.setColor(QPalette.ColorRole.WindowText, label)
    palette.setColor(QPalette.ColorRole.Base, canvas_bg)
    palette.setColor(QPalette.ColorRole.AlternateBase, sidebar_bg)
    palette.setColor(QPalette.ColorRole.Text, label)
    palette.setColor(QPalette.ColorRole.PlaceholderText, placeholder)
    palette.setColor(QPalette.ColorRole.Button, button_bg)
    palette.setColor(QPalette.ColorRole.ButtonText, label)
    palette.setColor(QPalette.ColorRole.Highlight, accent)
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#ffffff"))
    palette.setColor(QPalette.ColorRole.Link, QColor(theme.accent_text))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(theme.elevated_bg))
    palette.setColor(QPalette.ColorRole.ToolTipText, label)
    palette.setColor(QPalette.ColorRole.Mid, separator)
    palette.setColor(QPalette.ColorRole.Midlight, QColor(theme.border))
    palette.setColor(QPalette.ColorRole.Dark, QColor(theme.border_strong))

    for role in (
        QPalette.ColorRole.WindowText,
        QPalette.ColorRole.Text,
        QPalette.ColorRole.ButtonText,
    ):
        palette.setColor(QPalette.ColorGroup.Disabled, role, disabled)
    return palette


def build_app_stylesheet(theme: ThemePalette) -> str:
    """Render the unified QSS stylesheet for a :class:`ThemePalette`."""

    return f"""
/* Base & Window Chrome */
QWidget {{
    color: {theme.label};
    font-size: 13px;
}}
QMainWindow, QDialog {{
    background: {theme.window_bg};
    color: {theme.label};
}}
QMenuBar {{
    background: {theme.sidebar_bg};
    border-bottom: 1px solid {theme.separator};
    padding: 2px 6px;
    spacing: 2px;
    color: {theme.label};
}}
QMenuBar::item {{
    background: transparent;
    padding: 4px 10px;
    border-radius: 6px;
}}
QMenuBar::item:selected {{
    background: {theme.surface_hover};
}}
QMenuBar::item:pressed {{
    background: {theme.surface_pressed};
}}
QMenu {{
    background: {theme.elevated_bg};
    border: 1px solid {theme.border};
    border-radius: 10px;
    padding: 5px;
    color: {theme.label};
}}
QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 6px;
}}
QMenu::item:selected {{
    background: {theme.accent_fill};
    color: #ffffff;
}}
QMenu::item:disabled {{
    color: {theme.disabled_text};
}}
QMenu::separator {{
    height: 1px;
    background: {theme.separator};
    margin: 5px 8px;
}}
QStatusBar {{
    background: {theme.sidebar_bg};
    border-top: 1px solid {theme.separator};
    color: {theme.label_secondary};
    font-size: 12px;
    padding: 0 8px;
}}
QStatusBar::item {{
    border: none;
}}
QToolTip {{
    background: {theme.elevated_bg};
    color: {theme.label};
    border: 1px solid {theme.border};
    border-radius: 6px;
    padding: 5px 8px;
    font-size: 12px;
}}

/* Split Views & Hairline Dividers */
QSplitter {{
    background: transparent;
}}
QSplitter::handle {{
    background: {theme.separator};
}}
QSplitter::handle:horizontal {{
    width: 1px;
}}
QSplitter::handle:vertical {{
    height: 1px;
}}

/* Structural Panes */
QFrame#Sidebar {{
    background: {theme.sidebar_bg};
    border: none;
}}
QFrame#SidebarFooter {{
    background: {theme.sidebar_bg};
    border-top: 1px solid {theme.separator};
}}
QFrame#EditorPane {{
    background: {theme.canvas_bg};
    border: none;
}}
QFrame#EditorHeader {{
    background: {theme.canvas_bg};
    border-bottom: 1px solid {theme.separator};
}}
QFrame#FormatToolbar {{
    background: {theme.canvas_bg};
    border-bottom: 1px solid {theme.separator};
}}
QFrame#TemporaryCard {{
    background: {theme.sidebar_bg};
    border: none;
}}
QFrame#TemporaryHeader {{
    background: {theme.sidebar_bg};
    border-bottom: 1px solid {theme.separator};
}}
QWidget#EmptyState {{
    background: {theme.canvas_bg};
}}
QFrame#FillCard, QFrame#SettingsCard {{
    background: {theme.elevated_bg};
    border: 1px solid {theme.separator};
    border-radius: 12px;
}}
QFrame#WarningBanner {{
    background: {theme.warning_bg};
    border: 1px solid {theme.warning_border};
    border-radius: 10px;
}}
QWidget#AgentPanel {{
    background: {theme.sidebar_bg};
}}
QFrame#AgentHeader {{
    background: {theme.sidebar_bg};
    border-bottom: 1px solid {theme.separator};
}}
QFrame#AgentUtilityBar {{
    background: {theme.sidebar_bg};
    border-bottom: 1px solid {theme.separator};
}}
QFrame#AgentConversationCard {{
    background: {theme.canvas_bg};
    border: none;
}}
QFrame#AgentComposer {{
    background: {theme.sidebar_bg};
    border-top: 1px solid {theme.separator};
}}

/* Typography Hierarchy */
QLabel#SidebarBrand {{
    font-size: 14px;
    font-weight: 700;
    color: {theme.label};
}}
QLabel#SectionTitle {{
    font-size: 12px;
    font-weight: 600;
    color: {theme.label_secondary};
}}
QLabel#DocumentTitle {{
    font-size: 17px;
    font-weight: 700;
    color: {theme.label};
}}
QLabel#PanelTitle {{
    font-size: 15px;
    font-weight: 700;
    color: {theme.label};
}}
QLabel#DialogTitle, QLabel#AppTitle {{
    font-size: 19px;
    font-weight: 700;
    color: {theme.label};
}}
QLabel#CardTitle {{
    font-size: 13px;
    font-weight: 700;
    color: {theme.label};
}}
QLabel#Subtitle, QLabel#Hint, QLabel#Meta {{
    color: {theme.label_secondary};
    font-size: 12px;
}}
QLabel#StatusCaption {{
    color: {theme.label_tertiary};
    font-size: 12px;
}}
QLabel#MetaPill {{
    background: {theme.surface_subtle};
    color: {theme.label_secondary};
    border: 1px solid {theme.separator};
    border-radius: 10px;
    padding: 2px 8px;
    font-size: 11px;
    font-weight: 600;
}}
QLabel#WarningText {{
    color: {theme.warning_text};
    font-size: 12px;
}}
QLabel#EmptyTitle {{
    font-size: 17px;
    font-weight: 700;
    color: {theme.label};
}}
QLabel#EmptySubtitle {{
    font-size: 13px;
    color: {theme.label_secondary};
}}
QLabel#GroupTitle {{
    font-size: 12px;
    font-weight: 700;
    color: {theme.label_secondary};
}}

/* Inputs & Editors */
QLineEdit, QComboBox, QSpinBox, QKeySequenceEdit {{
    background: {theme.input_bg};
    color: {theme.label};
    border: 1px solid {theme.border};
    border-radius: 8px;
    padding: 5px 9px;
    min-height: 20px;
    selection-background-color: {theme.accent_fill};
    selection-color: #ffffff;
}}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QKeySequenceEdit:focus {{
    border: 2px solid {theme.accent};
    padding: 4px 8px;
}}
QLineEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QKeySequenceEdit:disabled {{
    background: {theme.surface_subtle};
    color: {theme.disabled_text};
    border-color: {theme.separator};
}}
QComboBox::drop-down {{
    border: none;
    width: 22px;
}}
QComboBox QAbstractItemView {{
    background: {theme.elevated_bg};
    color: {theme.label};
    border: 1px solid {theme.border};
    border-radius: 8px;
    padding: 4px;
    selection-background-color: {theme.accent_fill};
    selection-color: #ffffff;
}}
QPlainTextEdit#EditorCanvas, QTextBrowser#MarkdownPreview {{
    background: {theme.canvas_bg};
    color: {theme.label};
    border: none;
    padding: 2px 6px;
    font-size: 14px;
    selection-background-color: {theme.accent_soft_bg};
    selection-color: {theme.label};
}}
QPlainTextEdit#TemporaryCanvas {{
    background: {theme.sidebar_bg};
    color: {theme.label};
    border: none;
    padding: 2px 4px;
    font-size: 13px;
    selection-background-color: {theme.accent_soft_bg};
    selection-color: {theme.label};
}}
QTextEdit {{
    background: {theme.input_bg};
    color: {theme.label};
    border: 1px solid {theme.border};
    border-radius: 8px;
    padding: 6px 8px;
    selection-background-color: {theme.accent_fill};
    selection-color: #ffffff;
}}
QTextEdit:focus {{
    border: 2px solid {theme.accent};
    padding: 5px 7px;
}}
QLineEdit#InlineTitleEdit {{
    background: {theme.canvas_bg};
    color: {theme.label};
    border: 1px solid {theme.accent};
    border-radius: 5px;
    padding: 1px 4px;
    min-height: 18px;
}}
QLineEdit#InlineTitleEdit:focus {{
    border: 1px solid {theme.accent};
    padding: 1px 4px;
}}

/* Segmented Controls */
QFrame#SegmentedControl, QFrame#ModeSegmentedControl {{
    background: {theme.segmented_track};
    border: 1px solid {theme.separator};
    border-radius: 8px;
}}
QPushButton#CategoryButton, QPushButton#ModeButton {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 12px;
    font-weight: 600;
    min-height: 20px;
}}
QPushButton#CategoryButton:hover, QPushButton#ModeButton:hover {{
    color: {theme.label};
    background: {theme.surface_hover};
}}
QPushButton#CategoryButton:checked, QPushButton#ModeButton:checked {{
    background: {theme.segmented_active};
    color: {theme.label};
    border: 1px solid {theme.border};
}}
QPushButton#CategoryButton:focus, QPushButton#ModeButton:focus {{
    border: 2px solid {theme.accent};
}}

/* Buttons */
QPushButton, QToolButton {{
    background: {theme.surface_subtle};
    color: {theme.label};
    border: 1px solid {theme.border};
    border-radius: 8px;
    padding: 5px 12px;
    font-size: 13px;
    font-weight: 600;
    min-height: 20px;
}}
QPushButton:hover, QToolButton:hover {{
    background: {theme.surface_hover};
    border-color: {theme.border_strong};
}}
QPushButton:pressed, QToolButton:pressed {{
    background: {theme.surface_pressed};
}}
QPushButton:focus, QToolButton:focus {{
    border: 2px solid {theme.accent};
    padding: 4px 11px;
}}
QPushButton:disabled, QToolButton:disabled {{
    color: {theme.disabled_text};
    background: {theme.surface_subtle};
    border-color: {theme.separator};
}}
QPushButton#PrimaryButton, QToolButton#PrimaryButton {{
    background: {theme.accent_fill};
    color: #ffffff;
    border: 1px solid {theme.accent_fill};
}}
QPushButton#PrimaryButton:hover, QToolButton#PrimaryButton:hover {{
    background: {theme.accent_fill_hover};
    border-color: {theme.accent_fill_hover};
}}
QPushButton#PrimaryButton:pressed, QToolButton#PrimaryButton:pressed {{
    background: {theme.accent_fill_pressed};
    border-color: {theme.accent_fill_pressed};
}}
QPushButton#PrimaryButton:focus, QToolButton#PrimaryButton:focus {{
    border: 2px solid {theme.label};
    padding: 4px 11px;
}}
QPushButton#PrimaryButton:disabled, QToolButton#PrimaryButton:disabled {{
    background: {theme.surface_subtle};
    color: {theme.disabled_text};
    border-color: {theme.separator};
}}
QPushButton#PrimaryButton[running="true"] {{
    background: {theme.danger_bg};
    color: {theme.danger_text};
    border: 1px solid {theme.danger_border};
}}
QPushButton#PrimaryButton[running="true"]:hover {{
    background: {theme.danger_hover};
}}
QPushButton#DangerButton {{
    background: {theme.danger_bg};
    color: {theme.danger_text};
    border: 1px solid {theme.danger_border};
}}
QPushButton#DangerButton:hover {{
    background: {theme.danger_hover};
}}
QPushButton#DangerButton:disabled {{
    background: {theme.surface_subtle};
    color: {theme.disabled_text};
    border-color: {theme.separator};
}}
QPushButton#DangerGhostButton {{
    background: transparent;
    color: {theme.danger_text};
    border: 1px solid transparent;
    padding: 4px 9px;
    border-radius: 7px;
    font-size: 12px;
    font-weight: 600;
}}
QPushButton#DangerGhostButton:hover {{
    background: {theme.danger_bg};
    border-color: {theme.danger_border};
}}
QPushButton#DangerGhostButton:pressed {{
    background: {theme.danger_hover};
}}
QPushButton#DangerGhostButton:focus {{
    border: 2px solid {theme.danger_text};
    padding: 3px 8px;
}}
QPushButton#DangerGhostButton:disabled {{
    color: {theme.disabled_text};
    background: transparent;
    border-color: transparent;
}}
QPushButton#SubtleButton, QToolButton#SubtleButton {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 4px 8px;
    font-size: 12px;
    font-weight: 600;
}}
QPushButton#SubtleButton:hover, QToolButton#SubtleButton:hover {{
    background: {theme.surface_hover};
    color: {theme.label};
}}
QPushButton#SubtleButton:pressed, QToolButton#SubtleButton:pressed {{
    background: {theme.surface_pressed};
}}
QPushButton#SubtleButton:focus, QToolButton#SubtleButton:focus {{
    border: 2px solid {theme.accent};
    padding: 3px 7px;
}}
QPushButton#SidebarFooterButton {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 5px 8px;
    font-size: 12px;
    font-weight: 600;
}}
QPushButton#SidebarFooterButton:hover {{
    background: {theme.surface_hover};
    color: {theme.label};
}}
QPushButton#SidebarFooterButton:checked {{
    background: {theme.accent_soft_bg};
    color: {theme.accent_text};
    border-color: {theme.accent_soft_border};
}}
QPushButton#SidebarFooterButton:focus {{
    border: 2px solid {theme.accent};
    padding: 4px 7px;
}}
QPushButton#TemporaryButton {{
    background: {theme.surface_subtle};
    color: {theme.label};
    border: 1px solid {theme.border};
    border-radius: 8px;
    padding: 5px 10px;
    font-size: 12px;
    font-weight: 600;
}}
QPushButton#TemporaryButton:hover {{
    background: {theme.surface_hover};
}}
QPushButton#TemporaryButton:checked {{
    background: {theme.accent_soft_bg};
    color: {theme.accent_text};
    border-color: {theme.accent_soft_border};
}}
QPushButton#IconButton, QToolButton#IconButton, QToolButton#SearchBarButton {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 0;
}}
QPushButton#IconButton:hover, QToolButton#IconButton:hover, QToolButton#SearchBarButton:hover {{
    background: {theme.surface_hover};
    color: {theme.label};
}}
QPushButton#IconButton:pressed, QToolButton#IconButton:pressed, QToolButton#SearchBarButton:pressed {{
    background: {theme.surface_pressed};
}}
QPushButton#IconButton:checked, QToolButton#IconButton:checked {{
    background: {theme.accent_soft_bg};
    color: {theme.accent_text};
    border-color: {theme.accent_soft_border};
}}
QPushButton#IconButton:focus, QToolButton#IconButton:focus, QToolButton#SearchBarButton:focus {{
    border: 2px solid {theme.accent};
}}
QPushButton#FormatButton, QToolButton#FormatButton {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 3px 8px;
    font-size: 12px;
    font-weight: 600;
    min-height: 20px;
}}
QPushButton#FormatButton:hover, QToolButton#FormatButton:hover {{
    background: {theme.surface_subtle};
    color: {theme.label};
}}
QPushButton#FormatButton:pressed, QToolButton#FormatButton:pressed {{
    background: {theme.surface_pressed};
}}
QPushButton#FormatButton:focus, QToolButton#FormatButton:focus {{
    border: 2px solid {theme.accent};
    padding: 2px 7px;
}}
QPushButton#MiniButton, QPushButton#PinButton, QPushButton#GroupActionButton {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 2px 4px;
    font-size: 12px;
    font-weight: 600;
    min-height: 18px;
}}
QPushButton#MiniButton:hover, QPushButton#PinButton:hover, QPushButton#GroupActionButton:hover {{
    background: {theme.surface_hover};
    color: {theme.label};
}}
QPushButton#MiniButton:pressed, QPushButton#PinButton:pressed, QPushButton#GroupActionButton:pressed {{
    background: {theme.surface_pressed};
}}
QPushButton#MiniButton:focus, QPushButton#PinButton:focus, QPushButton#GroupActionButton:focus {{
    border: 1px solid {theme.accent};
}}
QPushButton#PinButton:checked {{
    background: {theme.pin_bg};
    color: {theme.pin_text};
    border-color: {theme.warning_border};
}}
QToolButton::menu-indicator {{
    image: none;
    width: 0;
}}

/* Sidebar List, Groups & Dividers */
QListWidget {{
    background: transparent;
    border: none;
    outline: none;
}}
QListWidget::item {{
    margin: 1px 0;
    border-radius: 7px;
    color: {theme.label};
}}
QListWidget::item:hover {{
    background: {theme.surface_hover};
}}
QListWidget::item:selected {{
    background: {theme.accent_soft_bg};
    color: {theme.accent_text};
}}
QFrame#GroupRow {{
    background: transparent;
    border: none;
    border-radius: 7px;
}}
QFrame#GroupRow:hover {{
    background: {theme.surface_hover};
}}
QToolButton#GroupToggleButton {{
    background: transparent;
    border: 1px solid transparent;
    border-radius: 5px;
    padding: 0;
    color: {theme.label_secondary};
}}
QToolButton#GroupToggleButton:hover {{
    background: {theme.surface_pressed};
}}
QToolButton#GroupToggleButton:focus {{
    border: 1px solid {theme.accent};
}}
QFrame#SectionDivider {{
    background: {theme.separator};
    border: none;
}}

/* Settings Navigation */
QListWidget#SettingsNav {{
    background: {theme.sidebar_bg};
    border-right: 1px solid {theme.separator};
    padding: 8px;
}}
QListWidget#SettingsNav::item {{
    padding: 8px 10px;
    margin: 2px 0;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    color: {theme.label_secondary};
}}
QListWidget#SettingsNav::item:hover {{
    background: {theme.surface_hover};
    color: {theme.label};
}}
QListWidget#SettingsNav::item:selected {{
    background: {theme.accent_soft_bg};
    color: {theme.accent_text};
}}
QScrollArea#SettingsScroll, QScrollArea#FillScroll, QScrollArea#TranscriptScroll {{
    background: transparent;
    border: none;
}}
QWidget#SettingsScrollContent, QWidget#FillScrollContent, QWidget#TranscriptScrollContent {{
    background: transparent;
}}

/* Search & Replace Bar */
QFrame#SearchReplaceBar {{
    background: {theme.elevated_bg};
    border: 1px solid {theme.border};
    border-radius: 10px;
}}

/* Scrollbars */
QScrollBar:vertical {{
    width: 8px;
    background: transparent;
    margin: 2px;
}}
QScrollBar::handle:vertical {{
    background: {theme.border_strong};
    border-radius: 3px;
    min-height: 28px;
}}
QScrollBar::handle:vertical:hover {{
    background: {theme.label_tertiary};
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
    background: transparent;
    height: 0;
}}
QScrollBar:horizontal {{
    height: 8px;
    background: transparent;
    margin: 2px;
}}
QScrollBar::handle:horizontal {{
    background: {theme.border_strong};
    border-radius: 3px;
    min-width: 28px;
}}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal,
QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
    background: transparent;
    width: 0;
}}

/* Agent Transcript Cards */
QFrame#TranscriptEntry {{
    background: {theme.assistant_bg};
    border: 1px solid {theme.assistant_border};
    border-radius: 10px;
}}
QFrame#TranscriptEntry[entryRole="user"] {{
    background: {theme.user_bg};
    border-color: {theme.user_border};
}}
QFrame#TranscriptEntry[entryRole="tool"] {{
    background: {theme.tool_bg};
    border-color: {theme.tool_border};
}}
QFrame#TranscriptEntry[entryRole="system"] {{
    background: {theme.system_bg};
    border-color: {theme.system_border};
}}
QToolButton#TranscriptToggle {{
    background: transparent;
    color: {theme.label_secondary};
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 0;
}}
QToolButton#TranscriptToggle:hover {{
    background: {theme.surface_hover};
    color: {theme.label};
}}
QToolButton#TranscriptToggle:pressed {{
    background: {theme.surface_pressed};
}}
QToolButton#TranscriptToggle:focus {{
    border: 2px solid {theme.accent};
}}
QLabel#TranscriptSpeaker {{
    color: {theme.label};
    font-size: 12px;
    font-weight: 700;
}}
QFrame#TranscriptEntry[entryRole="user"] QLabel#TranscriptSpeaker {{
    color: {theme.accent_text};
}}
QFrame#TranscriptEntry[entryRole="system"] QLabel#TranscriptSpeaker {{
    color: {theme.warning_text};
}}
QLabel#TranscriptSummary {{
    color: {theme.label_secondary};
    font-size: 12px;
    padding: 0;
}}
QTextBrowser#TranscriptContent {{
    background: transparent;
    color: {theme.label};
    border: none;
    padding: 0;
    font-size: 13px;
    selection-background-color: {theme.accent_soft_bg};
    selection-color: {theme.label};
}}
"""


def build_markdown_preview_css(theme: ThemePalette) -> str:
    """Return HTML default stylesheet for rendered Markdown previews."""

    return f"""
body {{
    color: {theme.label};
    font-size: 13.5px;
    line-height: 1.55;
}}
h1 {{
    font-size: 1.55em;
    font-weight: 700;
    color: {theme.label};
    margin-top: 12px;
    margin-bottom: 6px;
}}
h2 {{
    font-size: 1.3em;
    font-weight: 700;
    color: {theme.label};
    margin-top: 11px;
    margin-bottom: 5px;
}}
h3 {{
    font-size: 1.12em;
    font-weight: 700;
    color: {theme.label};
    margin-top: 9px;
    margin-bottom: 4px;
}}
p {{
    margin-top: 4px;
    margin-bottom: 6px;
}}
a {{
    color: {theme.accent_text};
    text-decoration: underline;
}}
code {{
    background-color: {theme.md_code_bg};
    color: {theme.md_code};
    font-family: Consolas, "Cascadia Mono", "SF Mono", monospace;
    font-size: 0.92em;
    padding: 1px 4px;
}}
pre {{
    background-color: {theme.md_code_bg};
    color: {theme.md_code};
    font-family: Consolas, "Cascadia Mono", "SF Mono", monospace;
    padding: 8px 10px;
    margin: 6px 0;
}}
blockquote {{
    color: {theme.md_quote};
    border-left: 3px solid {theme.border_strong};
    padding-left: 10px;
    margin-left: 4px;
}}
hr {{
    color: {theme.separator};
}}
table {{
    border-collapse: collapse;
    margin: 6px 0;
}}
th, td {{
    border: 1px solid {theme.separator};
    padding: 4px 8px;
}}
th {{
    background-color: {theme.surface_subtle};
    font-weight: 700;
}}
"""


def apply_theme_to_application(app: QApplication, theme: ThemePalette) -> None:
    """Apply palette and stylesheet globally so dialogs and menus stay cohesive."""

    app.setPalette(build_qt_palette(theme))
    app.setStyleSheet(build_app_stylesheet(theme))
