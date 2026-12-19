<p align="center">
  <img src="docs/icon.png" alt="Prompt Manager" width="88" height="88" />
</p>

<h1 align="center">Prompt Manager</h1>

<p align="center">
  本地优先的桌面 Markdown 提示词管理器（Python + PySide6），支持浅色/深色主题、占位符渲染、固定预设导入与可选 Agent 面板。<br/>
  A local-first desktop Markdown prompt manager built with Python and PySide6, featuring light/dark themes, placeholder rendering, reusable imports, and an optional Agent panel.
</p>

<p align="center">
  <a href="#简体中文">简体中文</a> · <a href="#english">English</a>
</p>

---

## 简体中文

**Prompt Manager** 将所有提示词、分组、设置和记忆值保存在本地 SQLite 数据库中，无需云端服务，开箱即用。

### 界面预览

| 浅色模式 · 编辑器与分组 | 深色模式 · Agent 面板 |
| --- | --- |
| ![Prompt Manager 浅色模式](docs/screenshots/main-light.png) | ![Prompt Manager 深色模式与 Agent 面板](docs/screenshots/main-dark-agent.png) |

| Markdown 渲染预览 | Agent 服务商设置 | 快捷键设置 |
| --- | --- | --- |
| ![Markdown 预览](docs/screenshots/preview-light.png) | ![Agent 设置](docs/screenshots/settings-agent.png) | ![快捷键设置](docs/screenshots/settings-shortcuts.png) |

### 核心特性

- **双类别管理与组合导入**：区分「提示词预设」与「固定预设」，支持通过 `=====IMPORT: 名称=====` 递归引用可复用片段，自动检测循环引用。
- **动态占位符替换**：使用 `=====REPLACE: 标题=====` 标记待填字段；渲染时弹窗收集输入并按条目记忆，下次自动填充。
- **Markdown 编辑器与预览**：支持语法高亮、标题折叠、行内查找/替换、选区扩展、整行复制/剪切/移动、拼音首字母补全导入名，以及不破坏撤销栈的一键渲染预览。
- **Apple HIG 浅色 / 深色主题**：跟随系统外观自动切换，统一配色、圆角、矢量图标与排版层级。
- **分组、置顶与拖拽导出**：支持一级分组、置顶、区域内拖拽排序；拖出条目即生成渲染后的临时 Markdown 文件（保留时间可配置，1–1440 分钟）。
- **可选 Agent 面板**：支持 OpenAI、OpenRouter、Ollama、Gemini、GLM 与自定义 OpenAI 兼容接口；支持流式回复、拖拽本地文件、受控数据库工具调用及 Ollama 模型显存卸载。
- **本地备份与恢复**：支持一键备份为日期目录快照，Agent 每次回复前自动生成会话快照并在退出时清理。
- **临时文本与自定义快捷键**：内置自动保存的 Markdown 便签面板，所有快捷键均可在设置中重映射并检测冲突。

### 安装与运行

要求 **Python ≥ 3.10** 及桌面图形环境。

```bash
git clone https://github.com/AlyoshaLV999/Prompt-Manager.git
cd Prompt-Manager

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate

pip install -e .
```

也可以仅安装运行依赖后直接启动：

```bash
pip install -r requirements.txt
python -m prompt_manager
```

三种等价启动方式：

```bash
prompt-manager           # 已安装为包
python -m prompt_manager # 模块方式运行
python launcher.py       # PyInstaller 入口脚本
```

常用命令行参数：

| 选项 | 说明 |
| --- | --- |
| `--data-dir PATH` | 覆盖默认数据目录（数据库与日志存放位置） |
| `--migrate-from PATH` | 首次启动时从指定旧版 SQLite 数据库导入 |

### 数据与环境变量

所有持久化数据存放在数据目录中的 `prompts.sqlite3`，解析顺序为 `--data-dir` → `PROMPT_MANAGER_DATA_DIR` → 平台默认目录：

- Windows：`%APPDATA%\PromptManager`
- macOS：`~/Library/Application Support/PromptManager`
- Linux：`$XDG_DATA_HOME/prompt-manager`（默认 `~/.local/share/prompt-manager`）

日志写入 `prompt_manager.log`（单文件 10 MiB，保留 5 个轮转文件）。

| 环境变量 | 说明 |
| --- | --- |
| `PROMPT_MANAGER_DATA_DIR` | 覆盖默认数据目录 |
| `PROMPT_MANAGER_LEGACY_DATABASE` | 指定旧版数据库迁移路径 |
| `OPENAI_API_KEY` / `OPENROUTER_API_KEY` / `GEMINI_API_KEY` / `GLM_API_KEY` | 对应服务商未保存 Key 时的后备来源 |

### Agent 支持的服务商

在「设置 → Agent」中选择服务商并配置地址、模型与 API Key：

| 服务商 | 默认 API 地址 | 默认模型 |
| --- | --- | --- |
| OpenAI | `https://api.openai.com/v1` | `gpt-4o-mini` |
| OpenRouter | `https://openrouter.ai/api/v1` | `openai/gpt-4o-mini` |
| Ollama | `http://localhost:11434/v1` | `qwen2.5:7b` |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` | `gemini-2.0-flash` |
| GLM | `https://open.bigmodel.cn/api/paas/v4` | `glm-4-flash` |
| 自定义（Custom） | 由用户填写 | 由用户填写 |

> [!TIP]
> 使用本地 Ollama 模型时，可直接在 Agent 面板顶部点击「卸载 Ollama」释放显存。

> [!WARNING]
> Agent 会话前自动创建的快照会在程序关闭时清理；如需长期保留可恢复状态，请手动点击「备份」。恢复数据库会完整覆盖当前数据且不可撤销。

### 常用快捷键

可在「设置 → 快捷键」中查看与修改：

| 动作 | 默认快捷键 |
| --- | --- |
| 插入替换 / 导入占位符 | `Ctrl+Alt+R` / `Ctrl+Alt+I` |
| 打开设置 | `Ctrl+,` |
| 查找 / 替换 | `Ctrl+F` / `Ctrl+R` |
| 扩展选区 | `Ctrl+W` |
| 上移 / 下移当前行 | `Alt+Shift+↑` / `Alt+Shift+↓` |
| 折叠 / 展开当前段落 | `Ctrl+-` / `Ctrl++` |
| 重命名条目 | `F2` |
| 复制当前选中提示词 | 双击 `Shift` |

### 打包为可执行文件

```bash
pip install -r requirements-build.txt
python build.py
```

输出文件位于 `dist/`，Windows 与 macOS 会自动生成并嵌入多分辨率图标。打包产物不包含任何用户数据。

### 项目结构

```text
prompt_manager/
├── app.py                  # 主入口、日志与系统外观初始化
├── service.py              # 用例层：校验、渲染、备份
├── storage.py              # SQLite 仓储、迁移与备份恢复（WAL 模式）
├── models.py               # Prompt / PromptGroup 领域模型
├── placeholders.py         # REPLACE / IMPORT 解析与递归渲染
├── agent.py                # OpenAI 兼容流式请求、工具定义与 Ollama 卸载
├── agent_panel.py          # 内嵌 Agent 对话面板
├── database_maintenance.py # 备份线程、恢复对话框与会话快照
├── drag_exports.py         # 拖拽导出临时 Markdown 管理
├── editor.py               # Markdown 编辑器与查找/替换栏
├── editor_highlighting.py  # 语法高亮与标题折叠
├── icon.py                 # 程序化应用图标
├── ui.py                   # 主窗口
├── ui_actions.py           # 数据库维护与 Agent 工具调度
├── ui_constants.py         # 默认快捷键与列表角色
├── ui_icons.py             # 矢量 UI 图标绘制
├── ui_list_actions.py      # 分组、置顶与拖拽排序
├── ui_settings.py          # 设置对话框（通用 / 快捷键 / Agent）
├── ui_theme.py             # Apple HIG 浅色/深色主题与样式表
└── ui_widgets.py           # 列表行、占位符弹窗与拖拽列表控件
```

---

## English

**Prompt Manager** keeps all prompts, groups, settings, and remembered placeholder values in a local SQLite database—no cloud required.

### Screenshots

| Light Mode · Editor & Groups | Dark Mode · Agent Panel |
| --- | --- |
| ![Prompt Manager Light Mode](docs/screenshots/main-light.png) | ![Prompt Manager Dark Mode with Agent Panel](docs/screenshots/main-dark-agent.png) |

| Markdown Preview | Agent Provider Settings | Shortcut Settings |
| --- | --- | --- |
| ![Markdown Preview](docs/screenshots/preview-light.png) | ![Agent Settings](docs/screenshots/settings-agent.png) | ![Shortcut Settings](docs/screenshots/settings-shortcuts.png) |

### Features

- **Two categories & recursive imports**: Manage "Prompt presets" and "Fixed presets". Reuse snippets via `=====IMPORT: Name=====` with circular-reference detection.
- **Dynamic placeholders**: Mark fillable fields with `=====REPLACE: Title=====`. Inputs are collected in a dialog, remembered per prompt, and pre-filled next time.
- **Markdown editor & preview**: Syntax highlighting, heading folding, inline find/replace, selection expansion, line copy/cut/move, pinyin-initial completion for import names, and a non-destructive render preview toggle.
- **Apple HIG light/dark theme**: Follows the OS color scheme automatically with cohesive palettes, spacing, and crisp vector icons.
- **Groups, pinning & drag export**: Organize into first-level groups, pin entries, reorder via drag and drop, or drag an entry out as a temporary rendered Markdown file (auto-expiring in 1–1440 min).
- **Optional Agent panel**: Supports OpenAI, OpenRouter, Ollama, Gemini, GLM, and custom OpenAI-compatible endpoints with streaming responses, dragged file context, bounded DB tool calls, and one-click Ollama VRAM unloading.
- **Local backup & restore**: One-click date-stamped snapshots, plus automatic per-reply snapshots during Agent sessions (cleaned up on exit).
- **Scratch pad & custom shortcuts**: Autosaved Markdown note panel and remappable shortcuts with conflict detection.

### Getting Started

Requires **Python ≥ 3.10** and a graphical desktop environment.

```bash
git clone https://github.com/AlyoshaLV999/Prompt-Manager.git
cd Prompt-Manager

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate

pip install -e .
```

Or install runtime dependencies directly:

```bash
pip install -r requirements.txt
python -m prompt_manager
```

Equivalent launch commands: `prompt-manager`, `python -m prompt_manager`, or `python launcher.py`.

| CLI Option | Description |
| --- | --- |
| `--data-dir PATH` | Override the default data directory (database and logs) |
| `--migrate-from PATH` | Import a legacy SQLite database on first launch |

### Data Directory & Providers

All data lives in `prompts.sqlite3`, resolved in order: `--data-dir` → `PROMPT_MANAGER_DATA_DIR` → platform default (`%APPDATA%\PromptManager`, `~/Library/Application Support/PromptManager`, or `$XDG_DATA_HOME/prompt-manager`). Logs rotate at 10 MiB × 5 files in `prompt_manager.log`.

| Provider | Default Base URL | Default Model |
| --- | --- | --- |
| OpenAI | `https://api.openai.com/v1` | `gpt-4o-mini` |
| OpenRouter | `https://openrouter.ai/api/v1` | `openai/gpt-4o-mini` |
| Ollama | `http://localhost:11434/v1` | `qwen2.5:7b` |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` | `gemini-2.0-flash` |
| GLM | `https://open.bigmodel.cn/api/paas/v4` | `glm-4-flash` |
| Custom | User-supplied | User-supplied |

> [!NOTE]
> Environment variables (`OPENAI_API_KEY`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GLM_API_KEY`) serve as fallbacks when no API key is saved in Settings.

> [!WARNING]
> Automatic Agent session snapshots are deleted when the app closes. Click **Backup** to keep long-lived restore points. Restoring overwrites all current data and cannot be undone.

### Building an Executable

```bash
pip install -r requirements-build.txt
python build.py
```

Outputs a standalone executable in `dist/` with embedded multi-resolution icons on Windows and macOS. User data is never bundled.
