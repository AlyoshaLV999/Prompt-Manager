"""PySide6 desktop user interface for Prompt Manager."""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QSplitter,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from .models import Prompt
from .service import PromptService, ValidationError
from .storage import StorageError


APP_STYLESHEET = """
QMainWindow, QDialog { background: #f5f6fa; color: #1f2430; }
QFrame#Sidebar, QFrame#EditorCard, QFrame#ToolbarCard, QFrame#FillCard {
    background: #ffffff; border: 1px solid #e6e8ef; border-radius: 16px;
}
QLabel#AppTitle { font-size: 26px; font-weight: 700; color: #151923; }
QLabel#Subtitle, QLabel#Hint, QLabel#Meta { color: #737a8c; }
QLineEdit, QTextEdit {
    background: #fbfbfd; border: 1px solid #dfe3eb; border-radius: 10px;
    padding: 8px 10px; selection-background-color: #8b7cf6;
}
QLineEdit:focus, QTextEdit:focus { border: 1px solid #8b7cf6; }
QPushButton {
    border: none; border-radius: 9px; padding: 9px 14px;
    background: #eef0f6; color: #353b4b; font-weight: 600;
}
QPushButton:hover { background: #e2e4ef; }
QPushButton#PrimaryButton { background: #6d5ce7; color: white; }
QPushButton#PrimaryButton:hover { background: #5e4ed3; }
QPushButton#DangerButton { color: #c33850; background: #fff0f2; }
QPushButton#MiniButton { padding: 5px 10px; border-radius: 8px; }
QListWidget { background: transparent; border: none; outline: none; }
QListWidget::item { margin: 3px 0; border-radius: 10px; }
QListWidget::item:selected { background: #eeecff; }
QScrollBar:vertical { width: 8px; background: transparent; }
QScrollBar::handle:vertical { background: #d5d8e2; border-radius: 4px; min-height: 28px; }
"""


class PromptListRow(QWidget):
    """Compact prompt title row with a non-blocking quick-copy action."""

    quick_copy_requested = Signal(int)

    def __init__(self, prompt: Prompt) -> None:
        super().__init__()
        self.prompt_id = prompt.id
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 8, 8, 8)
        title = QLabel(prompt.name)
        title.setToolTip(prompt.name)
        title.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        copy_button = QPushButton("复制")
        copy_button.setObjectName("MiniButton")
        copy_button.setToolTip("使用上次保存的占位符值复制")
        copy_button.clicked.connect(lambda: self.quick_copy_requested.emit(self.prompt_id))
        layout.addWidget(title)
        layout.addWidget(copy_button)


class FillPromptDialog(QDialog):
    """Collect placeholder values and copy a rendered prompt."""

    def __init__(
        self,
        service: PromptService,
        prompt: Prompt,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.service = service
        self.prompt = prompt
        self.fields: dict[str, QTextEdit] = {}
        self.setWindowTitle(f"使用提示词 · {prompt.name}")
        self.setMinimumSize(560, 420)
        self._build_ui()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 22, 24, 20)
        title = QLabel(self.prompt.name)
        title.setObjectName("AppTitle")
        root.addWidget(title)
        hint = QLabel("填写以下内容后复制，输入会自动记忆到下次使用。")
        hint.setObjectName("Subtitle")
        root.addWidget(hint)

        card = QFrame()
        card.setObjectName("FillCard")
        form = QFormLayout(card)
        form.setContentsMargins(16, 16, 16, 16)
        form.setVerticalSpacing(14)
        values = self.service.remembered_values(self.prompt.id)
        for placeholder in self.service.placeholders_for(self.prompt):
            field = QTextEdit()
            field.setPlaceholderText(f"输入 {placeholder}")
            field.setPlainText(values.get(placeholder, ""))
            field.setMinimumHeight(70)
            field.setMaximumHeight(130)
            field.setAcceptRichText(False)
            label = QLabel(placeholder)
            label.setWordWrap(True)
            form.addRow(label, field)
            self.fields[placeholder] = field
        root.addWidget(card, 1)

        buttons = QDialogButtonBox()
        copy_button = buttons.addButton("复制到剪贴板", QDialogButtonBox.ButtonRole.AcceptRole)
        copy_button.setObjectName("PrimaryButton")
        cancel_button = buttons.addButton("取消", QDialogButtonBox.ButtonRole.RejectRole)
        copy_button.clicked.connect(self._copy)
        cancel_button.clicked.connect(self.reject)
        root.addWidget(buttons)

    def _copy(self) -> None:
        values = {title: field.toPlainText() for title, field in self.fields.items()}
        try:
            self.service.save_values(self.prompt.id, values)
            rendered = self.service.render(self.prompt, values)
            QApplication.clipboard().setText(rendered)
            self.accept()
        except StorageError as exc:
            QMessageBox.critical(self, "无法保存输入", str(exc))


class MainWindow(QMainWindow):
    """Main window for browsing, editing, and using stored prompts."""

    def __init__(self, service: PromptService) -> None:
        super().__init__()
        self.service = service
        self.current_prompt_id: int | None = None
        self._loading_editor = False
        self.setWindowTitle("Prompt Manager")
        self.setMinimumSize(980, 650)
        self.resize(1180, 760)
        self.setStyleSheet(APP_STYLESHEET)
        self._build_ui()
        self.refresh_prompt_list()

    def _build_ui(self) -> None:
        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(26, 22, 26, 18)
        root.setSpacing(16)

        toolbar = QFrame()
        toolbar.setObjectName("ToolbarCard")
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar_layout.setContentsMargins(18, 14, 18, 14)
        title_box = QVBoxLayout()
        app_title = QLabel("Prompt Manager")
        app_title.setObjectName("AppTitle")
        subtitle = QLabel("把常用提示词放在一个清晰、可靠的地方")
        subtitle.setObjectName("Subtitle")
        title_box.addWidget(app_title)
        title_box.addWidget(subtitle)
        toolbar_layout.addLayout(title_box, 1)
        new_button = QPushButton("新建提示词")
        new_button.setObjectName("PrimaryButton")
        new_button.clicked.connect(self.new_prompt)
        use_button = QPushButton("使用提示词")
        use_button.clicked.connect(self.use_current_prompt)
        toolbar_layout.addWidget(use_button)
        toolbar_layout.addWidget(new_button)
        root.addWidget(toolbar)

        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setChildrenCollapsible(False)
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(14, 14, 14, 14)
        side_header = QHBoxLayout()
        side_label = QLabel("我的提示词")
        side_label.setStyleSheet("font-size: 16px; font-weight: 700;")
        self.count_label = QLabel()
        self.count_label.setObjectName("Meta")
        side_header.addWidget(side_label)
        side_header.addStretch()
        side_header.addWidget(self.count_label)
        side_layout.addLayout(side_header)
        self.prompt_list = QListWidget()
        self.prompt_list.currentItemChanged.connect(self._select_prompt)
        self.prompt_list.itemDoubleClicked.connect(lambda _item: self.use_current_prompt())
        side_layout.addWidget(self.prompt_list)
        splitter.addWidget(sidebar)

        editor = QFrame()
        editor.setObjectName("EditorCard")
        editor_layout = QVBoxLayout(editor)
        editor_layout.setContentsMargins(22, 20, 22, 20)
        editor_header = QHBoxLayout()
        editor_title = QLabel("编辑提示词")
        editor_title.setStyleSheet("font-size: 20px; font-weight: 700;")
        editor_header.addWidget(editor_title)
        editor_header.addStretch()
        self.meta_label = QLabel("")
        self.meta_label.setObjectName("Meta")
        editor_header.addWidget(self.meta_label)
        editor_layout.addLayout(editor_header)
        form = QFormLayout()
        form.setVerticalSpacing(12)
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("例如：产品需求分析")
        self.content_edit = QTextEdit()
        self.content_edit.setPlaceholderText(
            "输入 Markdown 提示词。\n\n可使用 =====REPLACE: 主题===== 创建可记忆的输入项。"
        )
        self.content_edit.setAcceptRichText(False)
        self.content_edit.setMinimumHeight(390)
        form.addRow("名称", self.name_edit)
        form.addRow("内容", self.content_edit)
        editor_layout.addLayout(form, 1)
        hint = QLabel("提示：主界面的“复制”会使用上次保存的输入；“使用提示词”可以重新填写。")
        hint.setObjectName("Hint")
        hint.setWordWrap(True)
        editor_layout.addWidget(hint)
        actions = QHBoxLayout()
        self.delete_button = QPushButton("删除")
        self.delete_button.setObjectName("DangerButton")
        self.delete_button.clicked.connect(self.delete_current_prompt)
        actions.addWidget(self.delete_button)
        actions.addStretch()
        save_button = QPushButton("保存修改")
        save_button.setObjectName("PrimaryButton")
        save_button.clicked.connect(self.save_current_prompt)
        actions.addWidget(save_button)
        editor_layout.addLayout(actions)
        splitter.addWidget(editor)
        splitter.setSizes([320, 800])
        root.addWidget(splitter, 1)
        self.setCentralWidget(central)
        self.statusBar().showMessage("准备就绪")

    def refresh_prompt_list(self, select_id: int | None = None) -> None:
        prompts = self.service.list_prompts()
        self.prompt_list.blockSignals(True)
        self.prompt_list.clear()
        for prompt in prompts:
            item = QListWidgetItem()
            item.setData(Qt.ItemDataRole.UserRole, prompt.id)
            row = PromptListRow(prompt)
            row.quick_copy_requested.connect(self.quick_copy)
            item.setSizeHint(row.sizeHint())
            self.prompt_list.addItem(item)
            self.prompt_list.setItemWidget(item, row)
        self.prompt_list.blockSignals(False)
        self.count_label.setText(f"{len(prompts)} 条")
        if select_id is not None:
            for index in range(self.prompt_list.count()):
                item = self.prompt_list.item(index)
                if item.data(Qt.ItemDataRole.UserRole) == select_id:
                    self.prompt_list.setCurrentItem(item)
                    return
        if prompts:
            self.prompt_list.setCurrentRow(0)
        else:
            self.new_prompt()

    def _select_prompt(self, current: QListWidgetItem | None, _previous: QListWidgetItem | None) -> None:
        if current is None:
            return
        prompt_id = current.data(Qt.ItemDataRole.UserRole)
        prompt = self.service.get_prompt(int(prompt_id))
        if prompt is not None:
            self._load_prompt_into_editor(prompt)

    def _load_prompt_into_editor(self, prompt: Prompt) -> None:
        self._loading_editor = True
        self.current_prompt_id = prompt.id
        self.name_edit.setText(prompt.name)
        self.content_edit.setPlainText(prompt.content)
        try:
            placeholder_count = len(self.service.placeholders_for(prompt))
        except ValidationError:
            placeholder_count = 0
        self.meta_label.setText(f"{placeholder_count} 个占位符")
        self.delete_button.setEnabled(True)
        self._loading_editor = False

    def new_prompt(self) -> None:
        self._loading_editor = True
        self.current_prompt_id = None
        self.prompt_list.clearSelection()
        self.name_edit.clear()
        self.content_edit.clear()
        self.meta_label.setText("新建")
        self.delete_button.setEnabled(False)
        self._loading_editor = False
        self.name_edit.setFocus()
        self.statusBar().showMessage("正在新建提示词")

    def save_current_prompt(self) -> None:
        try:
            if self.current_prompt_id is None:
                prompt = self.service.create_prompt(
                    self.name_edit.text(), self.content_edit.toPlainText()
                )
                message = "提示词已创建"
            else:
                prompt = self.service.update_prompt(
                    self.current_prompt_id,
                    self.name_edit.text(),
                    self.content_edit.toPlainText(),
                )
                message = "提示词已保存"
            self.refresh_prompt_list(prompt.id)
            self.statusBar().showMessage(message, 3500)
        except (ValidationError, StorageError) as exc:
            self._show_error(str(exc))

    def delete_current_prompt(self) -> None:
        if self.current_prompt_id is None:
            return
        answer = QMessageBox.question(
            self,
            "删除提示词",
            "确定删除当前提示词吗？已记忆的占位符输入也会一并删除。",
            QMessageBox.StandardButton.Cancel | QMessageBox.StandardButton.Yes,
            QMessageBox.StandardButton.Cancel,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        self.service.delete_prompt(self.current_prompt_id)
        self.refresh_prompt_list()
        self.statusBar().showMessage("提示词已删除", 3500)

    def use_current_prompt(self) -> None:
        if self.current_prompt_id is None:
            self._show_error("请先选择或保存一个提示词")
            return
        prompt = self.service.get_prompt(self.current_prompt_id)
        if prompt is None:
            self._show_error("提示词已不存在，请刷新后重试")
            return
        try:
            placeholders = self.service.placeholders_for(prompt)
            if not placeholders:
                self._copy_to_clipboard(self.service.render(prompt, {}), "提示词已复制")
                return
            result = FillPromptDialog(self.service, prompt, self).exec()
            if result == QDialog.DialogCode.Accepted:
                self.statusBar().showMessage("提示词已复制到剪贴板", 3500)
        except (ValidationError, StorageError) as exc:
            self._show_error(str(exc))

    def quick_copy(self, prompt_id: int) -> None:
        prompt = self.service.get_prompt(prompt_id)
        if prompt is None:
            self._show_error("提示词已不存在")
            return
        try:
            values = self.service.remembered_values(prompt.id)
            self._copy_to_clipboard(self.service.render(prompt, values), "已使用上次输入复制")
        except StorageError as exc:
            self._show_error(str(exc))

    def _copy_to_clipboard(self, text: str, message: str) -> None:
        QApplication.clipboard().setText(text)
        self.statusBar().showMessage(message, 3500)

    def _show_error(self, message: str) -> None:
        QMessageBox.critical(self, "无法完成操作", message)
