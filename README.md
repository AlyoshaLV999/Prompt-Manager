# Prompt Manager

[简体中文](#zh-cn) | [English](#english)

<a id="zh-cn"></a>
## 简体中文

Prompt Manager 是一个本地优先的桌面提示词管理器，使用 Python 和 PySide6 构建，当前版本为 `2.2.0`。它把常用提示词、可复用固定预设、分组管理、占位符输入、递归导入渲染和内置 Agent 面板放在同一个桌面应用中，数据保存在本机 SQLite 数据库。

本项目不依赖网络服务、Web API 或外部数据库。除 Agent 功能会连接你配置的 OpenAI 兼容服务外，所有提示词、设置和输入记忆都在本地处理。

### 核心特性

- **两类条目**：提示词预设（`prompt`）和固定预设（`fixed`）。固定预设可以被其他提示词通过 `=====IMPORT: 名称=====` 导入。
- **分组、置顶与拖拽排序**：支持一级分组、分组折叠、重命名/删除分组、条目置顶，以及同一区域内拖拽排序。
- **自动保存**：编辑名称或内容后自动保存；名称和内容不能为空。
- **占位符与输入记忆**：使用 `=====REPLACE: 标题=====` 定义输入项，渲染时弹出表单，输入值会被记住以便下次使用。
- **递归导入渲染**：使用 `=====IMPORT: 固定预设名=====` 展开固定预设，并检测循环导入。
- **使用与快速复制**：无占位符时直接复制渲染结果；有占位符时填写后复制。快速复制会使用上次保存的占位符值。
- **优化提示词**：将当前提示词渲染后，生成“无文件优化”或“有文件优化”指令并复制到剪贴板。
- **Markdown 编辑器**：支持 Markdown 高亮、查找替换、扩展选区、复制/剪切整行、上下移动行、标题段落折叠/展开，以及固定预设导入补全。
- **临时文本面板**：持久保存的临时记录区，内容自动保存到本地设置。
- **可配置快捷键**：在设置中修改编辑器与全局快捷键，并设置导航栏名称显示长度。
- **内置 Agent 面板**：连接 OpenAI 兼容接口，支持 OpenAI、Ollama、Gemini；可通过工具读取、创建、更新、删除、选择提示词，以及管理分组。
- **文本附件上下文**：Agent 输入框支持拖拽或选择文本文件，单文件 1 MiB、总计 4 MiB，最多 4 个附件。
- **本地数据库备份**：通过 Agent 面板一键创建 SQLite 在线备份，按日期保存到数据目录。
- **旧数据库迁移**：首次启动时可从旧版本数据库位置迁移到新的平台数据目录。

### 技术栈

| 组件 | 说明 |
| --- | --- |
| 语言 | Python 3.10+ |
| GUI | PySide6 6.6+，低于 7 |
| 存储 | SQLite（Python 标准库 `sqlite3`） |
| Agent 传输 | Python 标准库 `urllib`，OpenAI 兼容 `/chat/completions` |
| 打包 | setuptools + PyInstaller（`build.py`） |

### 项目结构

```text
prompt_manager/
├── __init__.py          # 包版本
├── __main__.py          # python -m prompt_manager 入口
├── app.py               # 命令行参数、QApplication、数据库迁移、主窗口启动
├── agent.py             # OpenAI 兼容请求、工具定义、Ollama 模型列表
├── agent_panel.py       # Agent 聊天面板、附件、工具调用循环
├── editor.py            # Markdown 编辑器、查找替换、折叠、导入补全
├── models.py            # Prompt / PromptGroup 数据模型
├── placeholders.py      # REPLACE / IMPORT 标记解析与替换
├── service.py           # 业务用例、校验、递归渲染、数据目录
├── storage.py           # SQLite 仓储、迁移、备份
└── ui.py                # 主窗口、设置、列表、对话框、Agent 工具执行
build.py                 # PyInstaller 构建脚本
launcher.py              # PyInstaller 入口
pyproject.toml           # 包元数据、依赖、脚本入口
```

核心模块职责：

| 模块 | 职责 |
| --- | --- |
| `app.py` | 解析 `--data-dir` / `--migrate-from`，创建 `QApplication`，准备数据库并启动主窗口。 |
| `service.py` | 封装业务用例、输入校验、递归导入渲染、默认数据目录和旧数据库候选路径。 |
| `storage.py` | SQLite 持久化、schema 初始化、旧数据库迁移、在线备份。 |
| `placeholders.py` | 解析 `=====REPLACE: ...=====` 与 `=====IMPORT: ...=====`，并执行替换。 |
| `editor.py` | 基于 `QPlainTextEdit` 的 Markdown 编辑器，包含高亮、查找替换、折叠和导入补全。 |
| `ui.py` | 主窗口、设置对话框、提示词列表、填充对话框、数据库备份线程和 Agent 工具执行。 |
| `agent.py` | OpenAI 兼容聊天请求、工具定义、Ollama `/api/tags` 模型列表获取。 |
| `agent_panel.py` | 嵌入式 Agent 面板、附件读取、工具调用循环和 Markdown 对话记录。 |

### 快速开始

#### 环境要求

- Python 3.10 或更高版本
- `pip`
- 可选：本地 Ollama 服务，用于 Ollama Agent
- 可选：PyInstaller，用于构建单文件可执行程序

#### 安装

```bash
git clone <repository-url>
cd <project-directory>

python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

python -m pip install -e .
```

#### 启动

```bash
python -m prompt_manager
```

安装后也可以使用脚本入口：

```bash
prompt-manager
```

或者从源码入口启动：

```bash
python launcher.py
```

#### 命令行参数

```bash
python -m prompt_manager --data-dir /path/to/data
python -m prompt_manager --migrate-from /path/to/old/prompts.sqlite3
```

| 参数 | 说明 |
| --- | --- |
| `--data-dir` | 覆盖持久化数据目录。数据库会写入该目录下的 `prompts.sqlite3`。 |
| `--migrate-from` | 首次启动时从指定的旧 SQLite 数据库迁移数据。目标数据库已存在时不会执行迁移。 |

### 数据与配置

#### 数据目录

默认数据目录由 `default_data_directory()` 决定：

| 平台 | 默认位置 |
| --- | --- |
| Windows | `%APPDATA%\PromptManager\prompts.sqlite3` |
| macOS | `~/Library/Application Support/PromptManager/prompts.sqlite3` |
| Linux | `$XDG_DATA_HOME/prompt-manager/prompts.sqlite3`，未设置时使用 `~/.local/share/prompt-manager/prompts.sqlite3` |

可以通过环境变量覆盖：

```bash
PROMPT_MANAGER_DATA_DIR=/path/to/data
```

#### 旧数据库迁移

首次启动且目标数据库不存在时，本项目会尝试从旧版本位置迁移数据库。候选位置包括：

- `--migrate-from` 指定的路径
- `PROMPT_MANAGER_LEGACY_DATABASE` 环境变量
- 可执行文件所在目录
- 当前工作目录
- 包根目录
- PyInstaller 解压目录
- 上述目录下的 `data/` 子目录

迁移使用 SQLite 在线备份 API，并在完成后执行完整性检查。源数据库不会被修改。

#### Agent 配置

Agent 设置保存在本地数据库中，但 API Key 只保留在本次运行内，不写入数据库。也可以在启动前设置环境变量：

```bash
OPENAI_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here
```

默认服务商配置：

| 服务商 | 默认 API 地址 | 默认模型 |
| --- | --- | --- |
| OpenAI | `https://api.openai.com/v1` | `gpt-4o-mini` |
| Ollama | `http://localhost:11434/v1` | `qwen2.5:7b` |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` | `gemini-2.0-flash` |

Ollama 的模型列表通过本机 `/api/tags` 获取，需要本地 Ollama 服务已启动。OpenAI 和 Gemini 使用 OpenAI 兼容接口。

### 使用方法

#### 提示词与固定预设

顶部类别按钮用于切换：

- **提示词预设**：普通提示词，可使用占位符和导入固定预设。
- **固定预设**：可复用的片段，通常被其他提示词通过 `=====IMPORT: 名称=====` 导入。

编辑名称或内容后会自动保存。名称和内容都不能为空。

#### 占位符语法

在提示词内容中使用：

```markdown
=====REPLACE: 主题=====
=====IMPORT: 代码质量要求=====
```

- `=====REPLACE: 标题=====` 会在使用提示词时生成输入框。
- `=====IMPORT: 固定预设名=====` 会递归展开同名固定预设，并检测循环导入。
- 输入过的替换值会按提示词记忆，快速复制时可直接复用。

#### 分组、置顶与排序

- 点击“新建分组”创建当前类别的一级分组。
- 分组默认折叠，可展开、重命名或删除。删除分组后条目会保留并移动到未分组区域。
- 条目行提供置顶和分组菜单。
- 可以将条目拖拽到同类别分组，或在同一分组/置顶区域内调整顺序。

#### Markdown 编辑器

编辑器支持：

- Markdown 高亮
- 查找与替换
- 扩展选区
- 复制/剪切整行
- 上移/下移当前行
- 按标题折叠/展开段落
- 固定预设导入补全，支持中文首字母筛选

常用快捷键可以在“设置”中查看和修改。

#### Agent 面板

点击主界面右上角“Agent”按钮打开嵌入式面板。Agent 可以：

- 列出、读取、创建、更新、删除、选择提示词
- 列出、创建分组
- 将提示词加入或移出分组
- 在回复中引用你附加的文本文件

可用工具包括：

`list_prompts`、`read_prompt`、`create_prompt`、`update_prompt`、`delete_prompt`、`select_prompt`、`list_groups`、`create_group`、`set_prompt_group`、`clear_prompt_group`。

删除提示词只会在你明确要求删除时执行。附件支持以下文本扩展名：

`.md`、`.markdown`、`.py`、`.txt`、`.yaml`、`.yml`、`.json`、`.html`、`.htm`、`.css`、`.js`、`.ts`、`.toml`、`.ini`、`.csv`、`.xml`、`.sql`、`.sh`

限制：

- 单个附件最大 1 MiB
- 附件总大小最大 4 MiB
- 最多 4 个附件
- 附件必须为 UTF-8 文本

#### 数据库备份

在 Agent 面板中点击“备份数据库”。备份会写入数据目录下的日期文件夹：

```text
<data-dir>/<YY-MM-DD>/prompts.sqlite3
```

同一天重复备份会替换当天快照。备份使用 SQLite 在线备份 API，并执行完整性检查。

### 构建桌面可执行文件

安装 PyInstaller 后运行：

```bash
python -m pip install pyinstaller
python build.py
```

构建脚本会调用 PyInstaller，生成单文件窗口程序：

```text
dist/PromptManager
```

Windows 上输出为 `dist/PromptManager.exe`。请在目标平台上执行构建，以生成对应平台的可执行文件。用户数据库不会打包进可执行文件，升级程序后会继续使用系统数据目录中的 `prompts.sqlite3`。

### 本地开发

以可编辑模式安装：

```bash
python -m pip install -e .
python -m prompt_manager
```

修改代码后直接重新启动应用即可。Agent 请求和数据库备份都通过 `QThread` 在后台执行，避免阻塞 GUI。

### 常见问题

**数据存储在哪里？**  
默认在平台数据目录中的 `prompts.sqlite3`。可以用 `--data-dir` 或 `PROMPT_MANAGER_DATA_DIR` 覆盖。

**Agent 的 API Key 会保存吗？**  
不会写入数据库。它只保留在本次运行内，也可以使用 `OPENAI_API_KEY` 或 `GEMINI_API_KEY` 环境变量。

**Ollama 模型列表为空怎么办？**  
确认本地 Ollama 服务已启动，并且 API 地址指向 Ollama 根地址或 `/v1` 地址。本项目会访问 `/api/tags` 获取模型列表。

**旧数据库如何迁移？**  
首次启动时使用 `--migrate-from` 指定旧数据库，或设置 `PROMPT_MANAGER_LEGACY_DATABASE`。迁移只在目标数据库不存在时执行。

**备份文件在哪里？**  
在数据目录下的 `<YY-MM-DD>/prompts.sqlite3`。

### License

MIT License。

---

<a id="english"></a>
## English

Prompt Manager is a local-first desktop prompt manager built with Python and PySide6, currently at version `2.2.0`. It keeps reusable prompts, fixed presets, groups, placeholder inputs, recursive imports, and an embedded Agent panel in one desktop application, with data stored in a local SQLite database.

This project does not depend on network services, Web APIs, or external databases. Apart from the Agent feature, which connects to your configured OpenAI-compatible provider, all prompts, settings, and remembered inputs are handled locally.

### Features

- **Two entry kinds**: prompt presets (`prompt`) and fixed presets (`fixed`). Fixed presets can be imported by other prompts with `=====IMPORT: name=====`.
- **Groups, pinning, and drag-and-drop ordering**: first-level groups, collapsible groups, rename/delete groups, pinned entries, and drag ordering within the same section.
- **Autosave**: name and content changes are saved automatically. Both name and content are required.
- **Placeholders and remembered inputs**: define inputs with `=====REPLACE: title=====`. A form is shown when rendering, and entered values are remembered for next time.
- **Recursive import rendering**: `=====IMPORT: fixed preset name=====` expands fixed presets and detects circular imports.
- **Use and quick copy**: prompts without placeholders are rendered and copied directly; prompts with placeholders open a fill dialog. Quick copy reuses the last saved placeholder values.
- **Prompt optimization**: render the current prompt, then copy a “no-file optimization” or “with-file optimization” instruction to the clipboard.
- **Markdown editor**: Markdown highlighting, find and replace, selection expansion, copy/cut current line, move line up/down, heading section folding, and fixed-preset import completion.
- **Temporary text panel**: a persistent scratchpad saved automatically to local settings.
- **Configurable shortcuts**: edit global and editor shortcuts in Settings, and configure the navigation name display length.
- **Embedded Agent panel**: connect to OpenAI-compatible APIs, including OpenAI, Ollama, and Gemini. The Agent can read, create, update, delete, and select prompts, and manage groups.
- **Text attachment context**: drag or choose text files in the Agent input. Each file is limited to 1 MiB, total attachments to 4 MiB, and up to 4 files.
- **Local database backup**: create a verified SQLite online backup from the Agent panel, stored by date in the data directory.
- **Legacy database migration**: migrate an older database into the new platform data directory on first launch.

### Tech Stack

| Component | Description |
| --- | --- |
| Language | Python 3.10+ |
| GUI | PySide6 6.6+ and below 7 |
| Storage | SQLite via the Python standard library `sqlite3` |
| Agent transport | Python standard library `urllib`, OpenAI-compatible `/chat/completions` |
| Packaging | setuptools + PyInstaller (`build.py`) |

### Project Structure

```text
prompt_manager/
├── __init__.py          # Package version
├── __main__.py          # python -m prompt_manager entry point
├── app.py               # CLI args, QApplication, database migration, main window startup
├── agent.py             # OpenAI-compatible requests, tool definitions, Ollama model list
├── agent_panel.py       # Agent chat panel, attachments, tool loop
├── editor.py            # Markdown editor, find/replace, folding, import completion
├── models.py            # Prompt / PromptGroup models
├── placeholders.py      # REPLACE / IMPORT marker parsing and replacement
├── service.py           # Use cases, validation, recursive rendering, data directory
├── storage.py           # SQLite repository, migration, backup
└── ui.py                # Main window, settings, lists, dialogs, Agent tool execution
build.py                 # PyInstaller build script
launcher.py              # PyInstaller entry point
pyproject.toml           # Package metadata, dependencies, script entry
```

Key module responsibilities:

| Module | Responsibility |
| --- | --- |
| `app.py` | Parses `--data-dir` / `--migrate-from`, creates `QApplication`, prepares the database, and starts the main window. |
| `service.py` | Business use cases, input validation, recursive import rendering, default data directory, and legacy database candidates. |
| `storage.py` | SQLite persistence, schema initialization, legacy migration, and online backup. |
| `placeholders.py` | Parses `=====REPLACE: ...=====` and `=====IMPORT: ...=====`, then performs replacement. |
| `editor.py` | `QPlainTextEdit`-based Markdown editor with highlighting, find/replace, folding, and import completion. |
| `ui.py` | Main window, settings dialog, prompt lists, fill dialog, backup thread, and Agent tool execution. |
| `agent.py` | OpenAI-compatible chat requests, tool definitions, and Ollama `/api/tags` model fetching. |
| `agent_panel.py` | Embedded Agent panel, attachment reading, tool-call loop, and Markdown transcript. |

### Getting Started

#### Prerequisites

- Python 3.10 or newer
- `pip`
- Optional: a local Ollama server for the Ollama Agent
- Optional: PyInstaller for building a single-file executable

#### Installation

```bash
git clone <repository-url>
cd <project-directory>

python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

python -m pip install -e .
```

#### Start

```bash
python -m prompt_manager
```

After installation, the script entry point is also available:

```bash
prompt-manager
```

Or start from the source launcher:

```bash
python launcher.py
```

#### Command-line Options

```bash
python -m prompt_manager --data-dir /path/to/data
python -m prompt_manager --migrate-from /path/to/old/prompts.sqlite3
```

| Option | Description |
| --- | --- |
| `--data-dir` | Override the persistent data directory. The database is written to `prompts.sqlite3` inside it. |
| `--migrate-from` | Import an existing legacy SQLite database on first launch. Migration is skipped if the destination database already exists. |

### Data and Configuration

#### Data Directory

The default data directory is determined by `default_data_directory()`:

| Platform | Default location |
| --- | --- |
| Windows | `%APPDATA%\PromptManager\prompts.sqlite3` |
| macOS | `~/Library/Application Support/PromptManager/prompts.sqlite3` |
| Linux | `$XDG_DATA_HOME/prompt-manager/prompts.sqlite3`, or `~/.local/share/prompt-manager/prompts.sqlite3` when unset |

Override it with:

```bash
PROMPT_MANAGER_DATA_DIR=/path/to/data
```

#### Legacy Database Migration

On first launch, when the destination database does not exist, the project tries to migrate from legacy locations. Candidates include:

- The path passed to `--migrate-from`
- The `PROMPT_MANAGER_LEGACY_DATABASE` environment variable
- The executable directory
- The current working directory
- The package root
- The PyInstaller extraction directory
- `data/` subdirectories under the above locations

Migration uses SQLite’s online backup API and runs an integrity check after copying. The source database is not modified.

#### Agent Configuration

Agent settings are stored in the local database, but the API key is kept only for the current run and is not written to the database. You can also provide it through environment variables:

```bash
OPENAI_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here
```

Default provider settings:

| Provider | Default API base URL | Default model |
| --- | --- | --- |
| OpenAI | `https://api.openai.com/v1` | `gpt-4o-mini` |
| Ollama | `http://localhost:11434/v1` | `qwen2.5:7b` |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` | `gemini-2.0-flash` |

Ollama model discovery uses the local `/api/tags` endpoint, so the local Ollama server must be running. OpenAI and Gemini use their OpenAI-compatible endpoints.

### Usage

#### Prompts and Fixed Presets

Use the category buttons at the top to switch between:

- **Prompt presets**: regular prompts that can use placeholders and import fixed presets.
- **Fixed presets**: reusable fragments usually imported by other prompts with `=====IMPORT: name=====`.

Name and content changes are saved automatically. Both fields are required.

#### Placeholder Syntax

Use the following markers inside prompt content:

```markdown
=====REPLACE: topic=====
=====IMPORT: code quality requirements=====
```

- `=====REPLACE: title=====` creates an input field when the prompt is used.
- `=====IMPORT: fixed preset name=====` recursively expands the fixed preset and detects circular imports.
- Entered replacement values are remembered per prompt and can be reused by quick copy.

#### Groups, Pinning, and Ordering

- Click “New Group” to create a first-level group for the current category.
- Groups start collapsed. You can expand, rename, or delete them. Deleting a group keeps its prompts and moves them to the ungrouped section.
- Each prompt row provides pinning and group menus.
- Drag prompts into groups of the same kind, or reorder prompts within the same group or pinned section.

#### Markdown Editor

The editor supports:

- Markdown highlighting
- Find and replace
- Selection expansion
- Copy/cut current line
- Move current line up/down
- Fold/unfold heading sections
- Fixed-preset import completion, including Chinese initial filtering

Common shortcuts can be viewed and changed in Settings.

#### Agent Panel

Click “Agent” in the top-right corner to open the embedded panel. The Agent can:

- List, read, create, update, delete, and select prompts
- List and create groups
- Assign prompts to groups or remove them from groups
- Reference text files you attach in its replies

Available tools:

`list_prompts`, `read_prompt`, `create_prompt`, `update_prompt`, `delete_prompt`, `select_prompt`, `list_groups`, `create_group`, `set_prompt_group`, `clear_prompt_group`.

Prompts are deleted only when you explicitly ask for deletion. Supported attachment extensions are:

`.md`, `.markdown`, `.py`, `.txt`, `.yaml`, `.yml`, `.json`, `.html`, `.htm`, `.css`, `.js`, `.ts`, `.toml`, `.ini`, `.csv`, `.xml`, `.sql`, `.sh`

Limits:

- Single attachment: 1 MiB
- Total attachments: 4 MiB
- Maximum 4 attachments
- Attachments must be UTF-8 text files

#### Database Backup

Click “Backup Database” in the Agent panel. Backups are written to a date folder under the data directory:

```text
<data-dir>/<YY-MM-DD>/prompts.sqlite3
```

Running another backup on the same day replaces that day’s snapshot. The backup uses SQLite’s online backup API and performs an integrity check.

### Build a Desktop Executable

Install PyInstaller and run:

```bash
python -m pip install pyinstaller
python build.py
```

The build script invokes PyInstaller and produces a single-file windowed executable:

```text
dist/PromptManager
```

On Windows, the output is `dist/PromptManager.exe`. Run the build on the target platform to produce an executable for that platform. User data is not bundled into the executable; after upgrading, the application continues to use `prompts.sqlite3` in the system data directory.

### Local Development

Install in editable mode:

```bash
python -m pip install -e .
python -m prompt_manager
```

Restart the application after changing code. Agent requests and database backups run through `QThread` so the GUI is not blocked.

### FAQ

**Where is data stored?**  
By default, in `prompts.sqlite3` under the platform data directory. Use `--data-dir` or `PROMPT_MANAGER_DATA_DIR` to override it.

**Is the Agent API key saved?**  
No. It is kept only for the current run and is not written to the database. You can also use the `OPENAI_API_KEY` or `GEMINI_API_KEY` environment variables.

**Why is the Ollama model list empty?**  
Make sure the local Ollama server is running and the API base URL points to the Ollama root or `/v1` address. This project fetches the model list from `/api/tags`.

**How do I migrate an old database?**  
On first launch, pass `--migrate-from` or set `PROMPT_MANAGER_LEGACY_DATABASE`. Migration only runs when the destination database does not exist.

**Where are backup files?**  
Under the data directory in `<YY-MM-DD>/prompts.sqlite3`.

### License

MIT License.