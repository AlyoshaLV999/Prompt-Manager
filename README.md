# Prompt Manager

一个面向个人工作流的 Markdown 提示词管理桌面应用。它支持提示词的新建、编辑、删除、命名、快速复制，以及可持久化的 `=====REPLACE: TITLE=====` 占位符输入记忆。

## 功能

- 使用 SQLite 保存提示词与占位符历史输入，程序完全退出后数据仍保留。
- 支持 Markdown 原文编辑；提示词内容不会被转义或改写。
- 使用提示词时自动识别占位符，并为每个不同的占位符标题展示输入框。
- 同一个占位符出现多次时只显示一个输入框，输入值会替换所有对应位置。
- 主界面的“复制”按钮会使用上次保存的占位符值快速复制；“使用提示词”用于本次交互填写。
- 采用浅色、圆角、留白充足的桌面 UI，风格借鉴 iOS 的清晰层级与低干扰交互。
- 提供 PyInstaller 单文件打包脚本，可生成 Windows/macOS/Linux 对应平台的可执行文件。

## 运行

需要 Python 3.10+。

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m prompt_manager
```

## 占位符格式

```markdown
你是一名产品经理，请帮我分析以下主题：

=====REPLACE: 主题===== 

请用中文输出，面向：=====REPLACE: 目标读者=====
```

占位符标题允许中文、英文、数字、下划线以及空格，不能为空。相同标题可在一条提示词中重复使用。

## 测试

```bash
python -m unittest discover -s tests -v
```

## 打包

```bash
python -m pip install -r requirements-build.txt
python build.py
```

构建结果位于 `dist/PromptManager`（Windows 下为 `PromptManager.exe`）。PyInstaller 必须在目标平台上运行，不能用 Windows 环境直接生成 macOS/Linux 可执行文件。

## 数据位置

默认数据目录：

- Windows：`%APPDATA%\\PromptManager`
- macOS：`~/Library/Application Support/PromptManager`
- Linux：`~/.local/share/prompt-manager`

数据库文件名为 `prompts.sqlite3`。调试或测试时可设置 `PROMPT_MANAGER_DATA_DIR` 覆盖默认位置，也可以使用 `--data-dir` 参数。

## 当前边界

这是一个本地单用户桌面应用，当前不包含云同步、多人协作、Markdown 富文本预览或跨设备同步。提示词本身和输入值保存在本机 SQLite 中，不会自动上传到网络。
