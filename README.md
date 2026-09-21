# Prompt Manager

一个面向个人工作流的 Markdown 提示词管理桌面应用。它支持提示词预设与固定预设分类、自动保存、Markdown 编辑辅助、可记忆输入占位符，以及可递归展开的固定预设引用。

## 功能

- “提示词预设”和“固定预设”分开管理，可用顶部按钮切换。
- 修改名称和内容后自动保存，不再需要“保存修改”按钮。
- 使用 `=====REPLACE: 标题=====` 创建需要用户填写的替换占位符。
- 使用 `=====IMPORT: 固定预设名=====` 引用固定预设；复制时自动递归展开，检测循环引用并保留可读提示。
- 输入 IMPORT 名称时提供联想，支持固定预设名称和中文拼音首字母匹配。
- Markdown 编辑辅助：标题、粗体、斜体、代码、引用、列表、链接、代码块格式按钮。
- 编辑器快捷键：`Ctrl +` / `Ctrl -` 折叠与展开，`Ctrl Shift +` / `Ctrl Shift -` 全部展开或折叠，`Ctrl W` 扩选。
- 可在“设置”中修改插入替换占位符、插入导入占位符和打开设置的快捷键。
- SQLite 本地保存数据，不会自动上传网络。

## 运行

需要 Python 3.10+。

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m prompt_manager
```

## 标记示例

```markdown
# 产品分析

=====IMPORT: 代码质量要求=====

请分析以下主题：=====REPLACE: 主题=====
```

固定预设“代码质量要求”会在复制时被其完整内容替换；替换占位符仍会弹出填写窗口。

## 测试与打包

```bash
python -m unittest discover -s tests -v
python -m pip install -r requirements-build.txt
python build.py
```

PyInstaller 必须在目标平台上运行，不能用 Windows 环境直接生成 macOS/Linux 可执行文件。

## 数据位置

默认数据目录：Windows 为 `%APPDATA%\\PromptManager`，macOS 为 `~/Library/Application Support/PromptManager`，Linux 为 `~/.local/share/prompt-manager`。可通过 `PROMPT_MANAGER_DATA_DIR` 或 `--data-dir` 覆盖。
