# agent-global-context

面向 AI Agent 和 AI IDE 的全局规则仓库。[根目录的 AGENTS.md](AGENTS.md) 是工具的唯一入口。Agent 根据每一步的交付目标和实际操作选择规则。英文文件是执行依据，[中文入口](AGENTS_ZH.md) 说明同一套规则。

## 目录结构

先读通用规则，再按任务加载各领域的 `AGENTS.md`。下图只展开通用层，省略中文对照文件和各领域的细则。

```text
agent-global-context/
├── AGENTS.md                 # 全局入口、任务分流与规则优先级
├── common/                   # 共享规则
│   ├── general/
│   │   ├── AGENTS.md         # 所有任务必读，按操作选择下列规则
│   │   ├── shell.md          # 执行本机或远程命令
│   │   ├── git.md            # Git 变更与提交
│   │   ├── investigation.md  # 调试与根因排查
│   │   └── task-execution.md # 长耗时任务、大文件传输与付费资源
│   ├── development/          # 软件开发
│   ├── machine/              # 机器操作
│   ├── research/             # 信息调研
│   ├── writing/              # 写作与知识整理
│   └── data/                 # 数据分析
└── personal/                 # 可选的个人规则，与 common/ 同名目录对应
    ├── general/              # 跨任务偏好，如回复语言
    ├── development/          # 个人开发约定
    ├── machine/              # 个人机器规则与本机 hosts.yaml
    ├── research/             # 调研偏好（按需创建）
    ├── writing/              # 写作偏好（按需创建）
    └── data/                 # 数据分析偏好（按需创建）
```

## 规则分流

| 入口 | 适用范围 |
|---|---|
| [通用](common/general/AGENTS_ZH.md) | 所有任务。按操作追加 Shell、Git、故障排查、长耗时任务、大文件传输和付费资源规则 |
| [调研](common/research/AGENTS_ZH.md) | 检索和核实外部信息，比较来源、时效与证据 |
| [写作](common/writing/AGENTS_ZH.md) | 撰写、编辑、翻译、摘要和知识整理 |
| [数据分析](common/data/AGENTS_ZH.md) | 清洗、关联、统计、可视化和结果复核 |
| [软件开发](common/development/README.md) | 软件设计、代码审查、实现、测试、调试和技术栈规则 |
| [机器操作](common/machine/README.md) | 主机检查与变更、远程操作、GPU、大文件和中转主机 |

共享规则位于 `common/`。每个入口都可以有同名的 `personal/<领域>/AGENTS.md` 个人覆盖文件。同一领域内个人规则优先，当前请求可以明确调整。开发和机器要求冲突时取更严格的一方，机器 `forbidden` 禁令始终有效。

### 分流示例

以下示例都包含通用规则。任务范围发生变化时，在下一步开始前追加相应规则。

| 任务 | 追加规则 |
|---|---|
| 在软件仓库里问一个日常问题 | 无 |
| 仅润色 Gradle 项目 README 中的致谢文字 | 写作 |
| 只读审查 Kotlin Spring Boot 控制器的 API 契约 | 开发，按审查对象读取 Kotlin、Spring Boot 和 HTTP API 规则 |
| 审查服务器 Compose 配置，再通过命令行部署到主机 | 审查时加载开发领域的部署和 Compose 细则。部署前追加机器和 Shell 规则 |
| 把给定文章翻译成英文 | 写作。中文回复偏好不改变译文语言 |
| 核实文章中的数据来源后再改写 | 调研、写作 |
| 用 Shell 临时运行脚本汇总项目内的 CSV | 数据分析、Shell |
| 把汇总脚本做成可复用的命令行工具并编写使用指南 | 数据分析、开发、写作。运行命令时再读 Shell |
| 整理笔记后通过命令行提交到 Git | 写作、Shell、Git |
| 在远程主机上排查磁盘占用异常 | 机器、Shell、故障排查 |
| 修改服务配置并通过命令行部署到主机，预计部署耗时 20 分钟 | 开发、机器、Shell、长耗时任务 |

更多操作场景见[通用规则验收示例](common/general/README.md)。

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
   - **直接本地使用**：在 `~/agent-global-context/personal/general/AGENTS.md` 中设置通用偏好，其他领域按需添加。外层仓库忽略个人文件。
   - **独立个人仓库挂载**：若使用独立的个人上下文仓库（如 `agent-personal-context`），在该仓库运行其 `./install.sh` 或 `install.ps1`，挂载 `general/`、`development/`、`machine/` 及已存在的可选领域目录。旧版用户升级后重新运行个人仓库的安装脚本以补齐链接。

3. 使用机器上下文时，复制 `common/machine/hosts.example.yaml` 为 `~/agent-global-context/personal/machine/hosts.yaml`，列出本机与需要操作的远程主机。每台运行 Agent 的机器各自维护一份，不跨机复制。详见 [机器上下文说明](common/machine/README.md)。

4. 在所用工具的全局或项目规则入口中引用根入口：

   ```md
   # Shared Agent Context

   Read and follow `~/agent-global-context/AGENTS.md`.
   ```

5. 仅软件开发项目需要在项目规则文件（如 `AGENTS.md` 或 `CLAUDE.md`）中添加 `Project Declarations` 一节，声明部署暴露程度与破坏性变更策略，模板见 [`project-declarations_ZH.md`](common/development/templates/project-declarations_ZH.md)。

## 关联仓库

本仓库专注于**声明式上下文规则**，可独立使用，也可按需与使用者自行维护的私有或本地伴生仓库配合：

- `agent-personal-context`（可选，使用者按需自建）：通用偏好与各领域个人规则，通过目录软链挂载到 `~/agent-global-context/personal/`。
- `agent-skills`（可选，使用者按需自建）：自定义可执行 Agent Skills，独立分发到各客户端的 skills 目录。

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

## 许可证

本项目采用 [MIT License](LICENSE) 开源。
