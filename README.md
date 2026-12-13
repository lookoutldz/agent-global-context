# agent-global-context

面向各类 AI Agent 与 AI IDE 的通用全局上下文仓库（工具无关，以 Markdown / YAML 为主）。它将通用软件开发规则、机器操作规则与可选的个人覆盖层清晰分离，通过单一入口 `~/agent-global-context/AGENTS.md` 按需引用，避免在不同工具配置中重复维护规则。

## 分层结构

| 目录 | 定位 | 是否入库 | 入口 |
|---|---|---|---|
| [`common/development/`](common/development/README.md) | 通用软件开发规则（编码、文档、测试、Git、排查、长耗时与付费任务、部署、语言与框架） | 是 | `~/agent-global-context/common/development/AGENTS.md` |
| [`common/machine/`](common/machine/README.md) | 通用机器操作安全规范与主机实践（远程 Windows、GPU、大体积文件、中转主机） | 是 | `~/agent-global-context/common/machine/AGENTS.md` |
| `personal/` | 可选的个人覆盖规则与本机清单（`hosts.yaml`、`.env` 等） | 否（仅追踪 `.gitkeep`） | `~/agent-global-context/personal/{development,machine}/AGENTS.md` |

同一领域内，`personal/` 中的规则优先于 `common/` 中冲突的规则；开发规则与机器规则同时适用时，遵循更严格的一方。

## 快速开始

1. 在仓库根目录运行安装脚本，将本仓库软链（Windows 为目录联接）到用户主目录：

   ```bash
   # macOS / Linux / Git Bash
   ./install.sh

   # Windows PowerShell
   .\install.ps1
   ```

   映射结果：

   ```text
   ~/agent-global-context -> <repo>
   ```

   若 `~/agent-global-context` 已存在非软链目录，脚本默认拒绝覆盖；确认后可传入 `--backup`（PowerShell 为 `-Backup`）先自动备份再链接。若已是软链但指向别处，可传入 `--force`（PowerShell 为 `-Force`）替换。

2. （可选）接入个人上下文：
   - **直接本地使用**：按需在 `~/agent-global-context/personal/development/` 或 `personal/machine/` 下放置个人规则文件（不会污染本仓库 Git 状态）。
   - **独立个人仓库挂载**：若使用独立的个人上下文仓库（如 `agent-personal-context`），在该仓库运行其 `./install.sh`，将其 `development/` 与 `machine/` 目录软链到 `~/agent-global-context/personal/` 下即可跨机同步。

3. 使用机器上下文时，复制 `common/machine/hosts.example.yaml` 为 `~/agent-global-context/personal/machine/hosts.yaml`，列出本机与需要操作的远程主机。每台运行 Agent 的机器各自维护一份，不跨机复制。详见 [机器上下文说明](common/machine/README.md)。

4. 在所用工具的全局或项目规则入口中引用根入口：

   ```md
   # Shared Agent Context

   Read and follow `~/agent-global-context/AGENTS.md`.
   ```

   若某些纯代码环境不需要机器上下文，也可只引用 `~/agent-global-context/common/development/AGENTS.md`（以及可选的 `~/agent-global-context/personal/development/AGENTS.md`）。

5. 在各项目的规则文件（如 `AGENTS.md` 或 `CLAUDE.md`）中添加 `Project Declarations` 一节，声明部署暴露程度与破坏性变更策略，模板见 [`project-declarations_ZH.md`](common/development/templates/project-declarations_ZH.md)。

## 关联仓库

本仓库专注于**声明式上下文规则**，可与以下同级仓库独立配合使用：

- `agent-personal-context`：个人偏好与自研库规则，通过目录软链挂载到 `~/agent-global-context/personal/`。
- `agent-skills`：自定义可执行 Agent Skills，独立分发到各客户端的 skills 目录。

## 常见 Agent 与 AI IDE 引用入口

| 工具 / 规范 | 全局入口路径 | 项目级入口路径 |
|---|---|---|
| **Codex** (OpenAI) | `~/.codex/AGENTS.md`（目录可由 `CODEX_HOME` 指定；同目录的 `AGENTS.override.md` 优先） | 从项目根到当前目录逐级读取 `AGENTS.md`（每级的 `AGENTS.override.md` 优先） |
| **Claude Code** (Anthropic) | `~/.claude/CLAUDE.md` | `./CLAUDE.md` 或 `./.claude/CLAUDE.md`；工作目录及上级均无 `CLAUDE.md` 时直接读取 `AGENTS.md`（v2.1.277+），否则在 `CLAUDE.md` 中用 `@AGENTS.md` 导入 |
| **Gemini CLI** (Google) | `~/.gemini/GEMINI.md` | `./GEMINI.md`（可在 `settings.json` 的 `context.fileName` 中指定读取 `AGENTS.md`） |
| **Antigravity** (Google) | `~/.gemini/GEMINI.md` 或 `~/.gemini/AGENTS.md`（也支持 `~/.gemini/config/` 下的同名文件及 `rules/*.md`） | 项目目录及上级至仓库根的 `AGENTS.md`、`GEMINI.md` 或 `.agents/rules/*.md`（兼容旧的 `.agent/rules/`） |
| **Goose** (Block) | `~/.config/goose/.goosehints` 或 `~/.config/goose/AGENTS.md` | 默认读取 `AGENTS.md` 和 `.goosehints`（文件名可由 `CONTEXT_FILE_NAMES` 指定）；git 仓库中从工作目录向上至仓库根 |
| **Pi** (earendil-works/pi) | `~/.pi/agent/AGENTS.md`（目录可由 `PI_CODING_AGENT_DIR` 指定；不读 `~/.agents/AGENTS.md`） | 从工作目录向上逐级读取 `AGENTS.md` 或 `CLAUDE.md`，含当前目录 |
| **DeepSeek Harness** (dsh) | `$DSH_HOME/AGENTS.md`（默认 `~/.dsh/AGENTS.md`），再读 `$DSH_AGENTS_HOME/AGENTS.md`（默认 `~/.agents/AGENTS.md`） | 从项目根到当前目录逐级读取 `AGENTS.md`、`CLAUDE.md` |
| **AGENTS.md 规范**（[agents.md](https://agents.md/)） | 未定义全局入口 | 仓库根 `AGENTS.md`；子目录可嵌套，离被编辑文件最近的优先 |
| **其他 AI IDE / Agent**（Cursor、Trae、Windsurf 等） | 在全局规则或自定义指令中引用上述路径 | 在项目规则目录或根 `AGENTS.md` 中引用 |
| **网页版对话客户端**（ChatGPT、Claude、Gemini 等） | 无本地入口，按需直接粘贴或上传对应规则文件 | 同左 |

## 规则与安全约定

- **中英同步**：英文规则文件是执行时的权威来源；`_ZH.md` 为中文说明。修改规则后运行 `python3 scripts/check_translations.py` 校验结构同步；修改脚本后运行 `python3 -B scripts/tests/test_check_translations.py`。
- **全仓脱敏**：所有纳入 Git 追踪的规则、模板与脚本均不得包含真实密钥、Token、私钥、内网真实 IP/主机名或私人凭据；示例一律使用占位符，真实敏感配置统一写入被 `.gitignore` 排除的 `.env` 或本机 `hosts.yaml`。
