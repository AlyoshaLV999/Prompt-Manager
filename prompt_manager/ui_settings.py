"""Settings dialog and provider model list refresh controls."""

from __future__ import annotations

import logging
import os

from PySide6.QtCore import QSize, QThread, Qt, Signal
from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import (
    QApplication, QComboBox, QDialog, QDialogButtonBox, QFormLayout, QFrame,
    QHBoxLayout, QLabel, QKeySequenceEdit, QLineEdit, QListWidget, QListWidgetItem,
    QMessageBox, QPushButton, QScrollArea, QSpinBox, QStackedWidget, QToolButton,
    QVBoxLayout, QWidget,
)

from .agent import (
    GLM_KNOWN_MODELS, PROVIDER_DEFAULTS, AgentRequestError,
    fetch_glm_models, fetch_ollama_models, provider_api_key, provider_config,
)
from .drag_exports import DEFAULT_RETENTION_MINUTES, MAX_RETENTION_MINUTES, MIN_RETENTION_MINUTES
from .service import PromptService
from .storage import StorageError
from .ui_constants import DEFAULT_ITEM_NAME_MAX_LENGTH, DEFAULT_SHORTCUTS, SHORTCUT_LABELS
from .ui_icons import create_icon
from .ui_theme import ThemePalette, resolve_palette

logger = logging.getLogger(f"{__package__}.ui")


class _ModelFetchThread(QThread):
    """Query a model provider that exposes a model discovery endpoint."""

    completed = Signal(object, str)

    def __init__(self, base_url: str, api_key: str = "", provider: str = "ollama", parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.base_url = base_url
        self.api_key = api_key
        self.provider = provider

    def run(self) -> None:
        try:
            if self.provider == "ollama":
                models = fetch_ollama_models(self.base_url)
            elif self.provider == "glm":
                models = fetch_glm_models(self.base_url, self.api_key)
            else:
                raise AgentRequestError(f"不支持的模型服务商: {self.provider}")
        except AgentRequestError as exc:
            self.completed.emit(None, str(exc))
        else:
            self.completed.emit(models, "")


class _ModelComboBox(QComboBox):
    """Editable model picker that asks for a refresh whenever its popup opens."""

    refresh_requested = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setEditable(True)
        self.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        self.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.setMinimumContentsLength(24)

    def showPopup(self) -> None:  # noqa: N802 - Qt override
        """Notify listeners before the popup becomes visible."""

        self.refresh_requested.emit()
        super().showPopup()


_PROVIDER_HINTS: dict[str, str] = {
    "openai": "API Key 会保存到本地数据库；留空时读取 OPENAI_API_KEY 环境变量。",
    "openrouter": "使用 OpenRouter 的 OpenAI 兼容接口；留空时读取 OPENROUTER_API_KEY 环境变量。",
    "ollama": "本机服务无需 API Key，模型列表通过 /api/tags 自动获取。",
    "gemini": "使用 Gemini 的 OpenAI 兼容接口；留空时读取 GEMINI_API_KEY 环境变量。",
    "glm": "使用智谱 AI 的 OpenAI 兼容接口；填写 API Key 后可获取服务端模型列表。",
    "custom": "自定义 OpenAI 兼容服务需填写完整的 API 地址与模型名称。",
}

_SHORTCUT_GROUPS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("全局操作", ("insert_replace", "insert_import", "settings", "rename_row_item")),
    ("编辑与查找", ("find", "replace", "expand_selection", "copy_line", "cut_line", "move_line_up", "move_line_down")),
    ("段落折叠", ("fold_section", "unfold_section", "unfold_section_recursive", "expand_all", "collapse_all")),
)

_PANE_TITLES: tuple[str, ...] = ("通用", "快捷键", "Agent")


class SettingsDialog(QDialog):
    """Edit general preferences, shortcuts, and OpenAI-compatible Agent settings."""

    _last_pane_index: int = 0

    def __init__(self, service: PromptService, shortcuts: dict[str, str], parent=None,
                 api_keys: dict[str, str] | None = None) -> None:
        super().__init__(parent)
        self.service = service
        self._theme: ThemePalette = getattr(parent, "_theme", resolve_palette(QApplication.instance()))
        self.shortcut_edits: dict[str, QKeySequenceEdit] = {}
        self.api_key_value = ""
        self._model_thread: _ModelFetchThread | None = None
        self._model_refresh_pending = False
        self._provider_config: dict[str, dict[str, str]] = {}
        settings = service.settings()
        for name in PROVIDER_DEFAULTS:
            url, model = provider_config(settings, name)
            persisted_key = provider_api_key(settings, name)
            has_saved_key = f"agent_{name}_api_key" in settings or (
                settings.get("agent_provider", "openai") == name and "agent_api_key" in settings
            )
            self._provider_config[name] = {
                "base_url": url,
                "model": model,
                "api_key": persisted_key if has_saved_key else (api_keys or {}).get(name, ""),
            }
        try:
            item_name_max_length = int(settings.get("item_name_max_length", DEFAULT_ITEM_NAME_MAX_LENGTH))
        except (TypeError, ValueError):
            item_name_max_length = DEFAULT_ITEM_NAME_MAX_LENGTH
        try:
            drag_retention_minutes = int(settings.get("drag_export_retention_minutes", DEFAULT_RETENTION_MINUTES))
        except (TypeError, ValueError):
            drag_retention_minutes = DEFAULT_RETENTION_MINUTES

        self.setWindowTitle("设置")
        self.setMinimumSize(700, 560)
        self.resize(740, 600)

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)

        self.settings_navigation = QListWidget()
        self.settings_navigation.setObjectName("SettingsNav")
        self.settings_navigation.setFixedWidth(156)
        self.settings_navigation.setIconSize(QSize(16, 16))
        for pane_title, icon_name in (
            ("通用", "sliders"),
            ("快捷键", "keyboard"),
            ("Agent", "agent"),
        ):
            item = QListWidgetItem(create_icon(icon_name, self._theme.label_secondary, 16), pane_title)
            self.settings_navigation.addItem(item)

        self.settings_pages = QStackedWidget()
        body.addWidget(self.settings_navigation)
        body.addWidget(self.settings_pages, 1)
        root.addLayout(body, 1)

        # Pane 0: General preferences
        general_page = QWidget()
        general_layout = QVBoxLayout(general_page)
        general_layout.setContentsMargins(24, 22, 24, 16)
        general_layout.setSpacing(14)
        general_title = QLabel("通用")
        general_title.setObjectName("DialogTitle")
        general_layout.addWidget(general_title)

        general_card = QFrame()
        general_card.setObjectName("SettingsCard")
        general_form = QFormLayout(general_card)
        general_form.setContentsMargins(18, 16, 18, 16)
        general_form.setHorizontalSpacing(18)
        general_form.setVerticalSpacing(14)
        self.item_name_length_edit = QSpinBox()
        self.item_name_length_edit.setRange(1, 100)
        self.item_name_length_edit.setValue(max(1, min(100, item_name_max_length)))
        self.item_name_length_edit.setSuffix(" 个字符")
        self.item_name_length_edit.setToolTip("导航栏中条目和分组名称超过此长度时显示省略号")
        general_form.addRow("名称显示长度", self.item_name_length_edit)
        self.drag_retention_edit = QSpinBox()
        self.drag_retention_edit.setRange(MIN_RETENTION_MINUTES, MAX_RETENTION_MINUTES)
        self.drag_retention_edit.setValue(max(MIN_RETENTION_MINUTES, min(MAX_RETENTION_MINUTES, drag_retention_minutes)))
        self.drag_retention_edit.setSuffix(" 分钟")
        self.drag_retention_edit.setToolTip("拖拽生成的临时 Markdown 文件超过此时长后自动删除")
        general_form.addRow("拖拽文件保留时间", self.drag_retention_edit)
        general_layout.addWidget(general_card)

        general_hint = QLabel("名称显示长度仅影响左侧栏折叠展示，不会截断真实条目名称。")
        general_hint.setObjectName("Hint")
        general_hint.setWordWrap(True)
        general_layout.addWidget(general_hint)
        general_layout.addStretch(1)
        self.settings_pages.addWidget(general_page)

        # Pane 1: Keyboard shortcuts
        shortcuts_page = QWidget()
        shortcuts_outer = QVBoxLayout(shortcuts_page)
        shortcuts_outer.setContentsMargins(24, 22, 16, 12)
        shortcuts_outer.setSpacing(12)
        shortcuts_header = QHBoxLayout()
        shortcuts_title = QLabel("快捷键")
        shortcuts_title.setObjectName("DialogTitle")
        reset_button = QPushButton("恢复默认")
        reset_button.setObjectName("SubtleButton")
        reset_button.setToolTip("将所有快捷键恢复为默认值（点击“保存设置”后生效）")
        reset_button.clicked.connect(self._reset_shortcuts)
        shortcuts_header.addWidget(shortcuts_title)
        shortcuts_header.addStretch(1)
        shortcuts_header.addWidget(reset_button)
        shortcuts_outer.addLayout(shortcuts_header)

        scroll = QScrollArea()
        scroll.setObjectName("SettingsScroll")
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_content = QWidget()
        scroll_content.setObjectName("SettingsScrollContent")
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(0, 0, 8, 8)
        scroll_layout.setSpacing(14)

        for group_name, keys in _SHORTCUT_GROUPS:
            group_label = QLabel(group_name)
            group_label.setObjectName("SectionTitle")
            scroll_layout.addWidget(group_label)
            card = QFrame()
            card.setObjectName("SettingsCard")
            form = QFormLayout(card)
            form.setContentsMargins(16, 12, 16, 12)
            form.setHorizontalSpacing(18)
            form.setVerticalSpacing(10)
            for key in keys:
                edit = QKeySequenceEdit(QKeySequence(shortcuts.get(key, DEFAULT_SHORTCUTS[key])))
                form.addRow(SHORTCUT_LABELS[key], edit)
                self.shortcut_edits[key] = edit
            scroll_layout.addWidget(card)

        shortcuts_tip = QLabel("编辑器快捷键在内容编辑区或临时文本区获得焦点时生效。")
        shortcuts_tip.setObjectName("Hint")
        shortcuts_tip.setWordWrap(True)
        scroll_layout.addWidget(shortcuts_tip)
        scroll_layout.addStretch(1)
        scroll.setWidget(scroll_content)
        shortcuts_outer.addWidget(scroll, 1)
        self.settings_pages.addWidget(shortcuts_page)

        # Pane 2: Agent provider configuration
        agent_page = QWidget()
        agent_layout = QVBoxLayout(agent_page)
        agent_layout.setContentsMargins(24, 22, 24, 16)
        agent_layout.setSpacing(14)
        agent_title = QLabel("Agent")
        agent_title.setObjectName("DialogTitle")
        agent_layout.addWidget(agent_title)

        agent_card = QFrame()
        agent_card.setObjectName("SettingsCard")
        agent_form = QFormLayout(agent_card)
        agent_form.setContentsMargins(18, 16, 18, 16)
        agent_form.setHorizontalSpacing(18)
        agent_form.setVerticalSpacing(14)
        self.agent_provider_edit = QComboBox()
        self.agent_provider_edit.addItem("OpenAI", "openai")
        self.agent_provider_edit.addItem("OpenRouter", "openrouter")
        self.agent_provider_edit.addItem("Ollama", "ollama")
        self.agent_provider_edit.addItem("Gemini", "gemini")
        self.agent_provider_edit.addItem("GLM", "glm")
        self.agent_provider_edit.addItem("自定义（OpenAI 兼容）", "custom")
        provider = settings.get("agent_provider", "openai")
        if provider not in PROVIDER_DEFAULTS:
            provider = "openai"
        provider_index = self.agent_provider_edit.findData(provider)
        self.agent_provider_edit.setCurrentIndex(max(0, provider_index))
        agent_form.addRow("服务商", self.agent_provider_edit)

        self.agent_base_url_edit = QLineEdit(self._provider_config[provider]["base_url"])
        self.agent_base_url_edit.setPlaceholderText("OpenAI 兼容 API 基础地址")
        agent_form.addRow("API 地址", self.agent_base_url_edit)

        model_row = QHBoxLayout()
        model_row.setSpacing(6)
        self.agent_model_edit = _ModelComboBox()
        self.agent_model_edit.setCurrentText(self._provider_config[provider]["model"])
        line_edit = self.agent_model_edit.lineEdit()
        if line_edit is not None:
            line_edit.setPlaceholderText("模型名称（可直接输入或选择）")
        self.agent_model_edit.setToolTip(
            "Ollama 和 GLM 可从下拉列表选择模型；也可以直接输入模型名称。"
        )
        self.agent_model_edit.refresh_requested.connect(self._refresh_agent_models)
        self.refresh_models_button = QToolButton()
        self.refresh_models_button.setObjectName("IconButton")
        self.refresh_models_button.setFixedSize(28, 28)
        self.refresh_models_button.setIcon(create_icon("refresh", self._theme.label_secondary, 15))
        self.refresh_models_button.setToolTip("刷新可用模型列表")
        self.refresh_models_button.setAccessibleName("刷新模型列表")
        self.refresh_models_button.clicked.connect(self._refresh_agent_models)
        model_row.addWidget(self.agent_model_edit, 1)
        model_row.addWidget(self.refresh_models_button)
        agent_form.addRow("模型", model_row)

        self.model_status_label = QLabel()
        self.model_status_label.setObjectName("Meta")
        agent_form.addRow("", self.model_status_label)

        self.agent_api_key_edit = QLineEdit()
        self.agent_api_key_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.agent_api_key_edit.setPlaceholderText("留空时读取对应服务商的环境变量")
        api_key = self._provider_config[provider]["api_key"]
        self.agent_api_key_edit.setText(api_key)
        agent_form.addRow("API Key", self.agent_api_key_edit)
        agent_layout.addWidget(agent_card)

        self._agent_hint_label = QLabel(_PROVIDER_HINTS.get(provider, ""))
        self._agent_hint_label.setObjectName("Hint")
        self._agent_hint_label.setWordWrap(True)
        agent_layout.addWidget(self._agent_hint_label)
        agent_layout.addStretch(1)

        self._agent_provider = provider
        self.refresh_models_button.setVisible(provider in ("ollama", "glm"))
        self.agent_provider_edit.currentIndexChanged.connect(self._update_agent_provider_defaults)
        self._set_model_options(GLM_KNOWN_MODELS if provider == "glm" else [])
        self.model_status_label.setText("可选择建议模型，或输入自己的模型名称" if provider == "glm" else "")
        if provider in ("ollama", "glm"):
            self._refresh_agent_models()
        self.settings_pages.addWidget(agent_page)

        self.settings_navigation.currentRowChanged.connect(self._on_pane_changed)
        initial_pane = max(0, min(len(_PANE_TITLES) - 1, SettingsDialog._last_pane_index))
        self.settings_navigation.setCurrentRow(initial_pane)

        footer = QFrame()
        footer.setObjectName("SidebarFooter")
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(20, 12, 20, 12)
        buttons = QDialogButtonBox()
        save_button = buttons.addButton("保存设置", QDialogButtonBox.ButtonRole.AcceptRole)
        save_button.setObjectName("PrimaryButton")
        save_button.setDefault(True)
        cancel_button = buttons.addButton("取消", QDialogButtonBox.ButtonRole.RejectRole)
        save_button.clicked.connect(self._save)
        cancel_button.clicked.connect(self.reject)
        footer_layout.addStretch(1)
        footer_layout.addWidget(buttons)
        root.addWidget(footer)

    def _on_pane_changed(self, index: int) -> None:
        if 0 <= index < len(_PANE_TITLES):
            self.settings_pages.setCurrentIndex(index)
            self.setWindowTitle(f"设置 · {_PANE_TITLES[index]}")
            SettingsDialog._last_pane_index = index

    def _reset_shortcuts(self) -> None:
        for key, edit in self.shortcut_edits.items():
            edit.setKeySequence(QKeySequence(DEFAULT_SHORTCUTS[key]))

    def _save_provider_config(self, provider: str) -> None:
        """Save the current values for the given provider to the per-provider cache.

        This cache persists across provider switches so that users can switch
        back to OpenAI and see their previous OpenAI settings (URL, model,
        API key) instead of OpenAI's default values.
        """

        config = {
            "base_url": self.agent_base_url_edit.text().strip(),
            "model": self.agent_model_edit.currentText().strip(),
            "api_key": self.agent_api_key_edit.text().strip(),
        }
        self._provider_config[provider] = config

    def _load_provider_config(self, provider: str) -> None:
        """Restore this provider's persisted or newly edited session values."""

        config = self._provider_config[provider]
        self.agent_base_url_edit.setText(config["base_url"])
        self.agent_model_edit.setCurrentText(config["model"])
        # Always load from persisted config (session or disk)
        self.agent_api_key_edit.setText(config.get("api_key", ""))

    def _update_agent_provider_defaults(self) -> None:
        """Save current provider config, restore target provider config, and fetch models if needed."""

        target_provider = str(self.agent_provider_edit.currentData())
        if target_provider == self._agent_provider:
            return
        logger.info("User changed Agent provider from %s to %s", self._agent_provider, target_provider)
        self._save_provider_config(self._agent_provider)
        self._load_provider_config(target_provider)
        self._agent_provider = target_provider
        self._agent_hint_label.setText(_PROVIDER_HINTS.get(target_provider, ""))
        self.refresh_models_button.setVisible(target_provider in ("ollama", "glm"))
        self._set_model_options(GLM_KNOWN_MODELS if target_provider == "glm" else [])
        self.model_status_label.setText("可选择建议模型，或输入自己的模型名称" if target_provider == "glm" else "")

        # Fetch models only for providers with a supported discovery endpoint.
        if target_provider in ("ollama", "glm"):
            self._refresh_agent_models()

    def _refresh_agent_models(self) -> None:
        """Fetch the selected provider's models without blocking the dialog."""

        provider = str(self.agent_provider_edit.currentData())
        if provider not in ("ollama", "glm"):
            return
        if self._model_thread is not None and self._model_thread.isRunning():
            self._model_refresh_pending = True
            return
        base_url = self.agent_base_url_edit.text().strip()
        key = self.agent_api_key_edit.text().strip()
        if provider == "glm":
            key = key or os.environ.get("GLM_API_KEY", "")
        if provider == "glm" and not key:
            logger.debug("GLM model suggestions used because no API key is configured")
            self._set_model_options(GLM_KNOWN_MODELS)
            return
        logger.info("User requested Agent model list provider=%s", provider)
        self.model_status_label.setText("正在获取模型列表…")
        thread = _ModelFetchThread(base_url, key, provider, QApplication.instance())
        thread.completed.connect(self._on_agent_models_fetched)
        thread.finished.connect(self._on_model_thread_finished)
        thread.finished.connect(thread.deleteLater)
        self._model_thread = thread
        thread.start()

    def _on_agent_models_fetched(self, models: object, error: str) -> None:
        """Replace the combo box entries with detected models, preserving user input."""

        thread = self.sender()
        if (thread is not self._model_thread or
            thread.provider != str(self.agent_provider_edit.currentData()) or
            thread.base_url != self.agent_base_url_edit.text().strip() or
            thread.api_key != (self.agent_api_key_edit.text().strip() or
                               (os.environ.get("GLM_API_KEY", "") if thread.provider == "glm" else ""))):
            return
        if error:
            logger.warning("Agent model list failed provider=%s response_chars=%d", thread.provider, len(error))
            self.model_status_label.setText("无法获取模型列表；可直接输入模型名称")
            return
        if not isinstance(models, list) or not models:
            logger.warning("Agent model list empty provider=%s", thread.provider)
            self.model_status_label.setText("服务端未返回模型；可直接输入模型名称")
            return
        logger.info("Agent model list loaded provider=%s count=%d", thread.provider, len(models))
        self._set_model_options([str(model) for model in models])
        self.model_status_label.setText(f"已获取 {len(models)} 个模型")

    def _set_model_options(self, names: list[str]) -> None:
        """Update suggestions without replacing a custom model name."""

        combo = self.agent_model_edit
        current_text = combo.currentText().strip()
        combo.blockSignals(True)
        try:
            combo.clear()
            combo.addItems(names)
            combo.setCurrentText(current_text)
        finally:
            combo.blockSignals(False)

    def _on_model_thread_finished(self) -> None:
        thread = self.sender()
        if thread is self._model_thread:
            self._model_thread = None
            if self._model_refresh_pending:
                self._model_refresh_pending = False
                self._refresh_agent_models()

    def _save(self) -> None:
        values = {key: edit.keySequence().toString() for key, edit in self.shortcut_edits.items()}
        configured: dict[str, str] = {}
        for key, sequence in values.items():
            normalized = QKeySequence(sequence).toString()
            if not normalized:
                continue
            previous = configured.get(normalized)
            if previous is not None:
                logger.warning("Settings save rejected duplicate shortcuts first=%s second=%s", previous, key)
                QMessageBox.warning(
                    self,
                    "快捷键重复",
                    f"“{SHORTCUT_LABELS[previous]}”和“{SHORTCUT_LABELS[key]}”使用了相同快捷键。",
                )
                return
            configured[normalized] = key
        values["item_name_max_length"] = str(self.item_name_length_edit.value())
        values["drag_export_retention_minutes"] = str(self.drag_retention_edit.value())
        self._save_provider_config(self._agent_provider)
        values["agent_provider"] = str(self.agent_provider_edit.currentData())
        for provider, config in self._provider_config.items():
            values[f"agent_{provider}_base_url"] = config["base_url"]
            values[f"agent_{provider}_model"] = config["model"]
            values[f"agent_{provider}_api_key"] = config["api_key"]
        current = self._provider_config[self._agent_provider]
        values["agent_base_url"] = current["base_url"]
        values["agent_model"] = current["model"]
        values["agent_api_key"] = current["api_key"]
        try:
            self.service.save_settings(values)
        except StorageError as exc:
            logger.warning("Settings save failed error=%s", type(exc).__name__)
            QMessageBox.critical(self, "保存设置失败", str(exc))
            return
        logger.info("User saved settings provider=%s shortcut_count=%d", self._agent_provider, len(configured))
        self.api_key_values = {name: config["api_key"] for name, config in self._provider_config.items()}
        self.api_key_value = current["api_key"]
        self.accept()