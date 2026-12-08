# 机器上下文

本文件是机器专属上下文的入口。英文版 `AGENTS.md` 是 Agent 执行规则的权威来源，本文件为中文说明。配套文件应位于 `~/agent-global-context/common/machine/`。

## 规则优先级

任务同时涉及修改软件时，`~/agent-global-context/common/development/AGENTS.md` 与本规则一并适用。两者不一致时，遵循更严格的一方。

若 `~/agent-global-context/personal/machine/AGENTS.md` 存在，其中的个人规则优先于本目录中冲突的规则，除非当前需求明确说明；但 `forbidden` 规则不能被移除或覆盖。

## 主机

`~/agent-global-context/personal/machine/hosts.yaml` 列出 Agent 可以操作的机器，包括 Agent 自己运行的这台。一台主机的规则是文件中的 `defaults` 加上该主机自己的条目。条目中的 `forbidden`、`confirm_before` 和 `trusted_sources` 是在 `defaults` 之上追加，不会移除其中任何一项。未登记在 `hosts.yaml` 中的主机遵循 `defaults`。

- 提出或执行机器变更前，先读取 `hosts.yaml`。文件不存在时，只允许只读检查，并向用户索要该文件。
- 会话所在的机器，是 `machine_id` 与实际机器 ID 一致的那个条目。机器 ID 的读取方式：macOS 用 `ioreg -rd1 -c IOPlatformExpertDevice` 中的 `IOPlatformUUID`，Windows 用 `HKLM\SOFTWARE\Microsoft\Cryptography` 下的 `MachineGuid`，Linux 用 `/etc/machine-id`。不要用主机名识别机器，主机名可能自行变化。
- 没有条目匹配，或会话运行在容器（`/.dockerenv` 或 `/run/.containerenv`）或 WSL（`WSL_DISTRO_NAME`）中时，说明会话实际运行在哪台机器上，并按 `hosts.yaml` 未登记的主机处理。容器或 WSL 不等同于其所在的宿主机，即使其机器 ID 与宿主机条目一致。
- 会话运行在 SSH 会话（`SSH_CONNECTION`）中时，与机器 ID 匹配的条目照常适用。需说明会话运行在哪台主机上，因为它不是用户面前的那台机器。
- 不要推断条目中没有写明的事实，需要时实时检查。
- 不得在 `hosts.yaml` 中保存密钥、凭据、令牌或私钥。

任务需要时读取以下实践：

- 执行本机或远程 Shell 命令（非交互标志、超时与后台重定向）：`~/agent-global-context/common/development/AGENTS.md` 中的“Shell 命令”一节。
- 预计超过 10 分钟的长步骤、大文件传输或消耗付费资源：`~/agent-global-context/common/development/general/task-execution.md`。
- 通过 SSH 操作 Windows 主机：`~/agent-global-context/common/machine/practices/remote-windows.md`。
- 运行 GPU 任务：`~/agent-global-context/common/machine/practices/gpu-jobs.md`。
- 下载或存放模型、数据集、大型包缓存等大体积文件：`~/agent-global-context/common/machine/practices/large-files.md`。
- 考虑或使用中转主机进行网络传输：`~/agent-global-context/common/machine/practices/relay-hosts.md`。

## 机器变更

机器变更指在项目工作区之外改变主机的任何操作，包括安装、升级或卸载软件；修改系统或用户配置、服务、计划任务、用户、权限、环境变量、网络、防火墙或 SSH 设置；创建或删除 Docker 容器、镜像、卷或网络。编辑项目工作区内的文件、运行项目自身的构建、测试和依赖安装命令（仅限项目产物、项目依赖或缓存，以及这些命令自行创建并清理的容器等临时资源），以及在会话临时目录中写入文件，不属于机器变更。实际副作用优先于命令名称：若构建、测试或安装命令会修改或删除项目工作区之外已有的主机配置或资源，仍按机器变更处理，受目标主机的 `forbidden` 和 `confirm_before` 规则约束。

## 安全

- 不得执行 `forbidden` 中列出的操作，不论用什么命令实现，用户确认也不例外。
- 执行 `confirm_before` 中列出的机器变更前，须先取得用户对该主机和操作的明确确认。主机设置了 `read_only: true`，或未登记在 `hosts.yaml` 中时，任何机器变更都须先确认。这些确认只适用于机器变更；项目工作区内的工作遵循开发规则。
- 任何机器变更前，用 `id` 说明目标主机和要执行的操作。
- 文件放在条目 `directories` 中声明的目录。任务需要条目未声明的目录时，询问用户一次该目录在哪里，不要自行选定。模型、缓存等工具数据改为遵循 `~/agent-global-context/common/machine/practices/large-files.md`。
- 用条目中的 `package_manager` 安装软件；安装前先检查是否已有可用版本，包括 sdkman、fnm、mise、pyenv 等版本管理器中的版本。
- 只使用主机已配置的包源、镜像和代理，或主机规则中 `trusted_sources` 列出的源。添加或切换到其他源前先询问用户。
- 遵循条目中的 `notes`。
- 未经用户同意，不要停止或结束不是 Agent 启动的进程。

## 远程主机

- 远程命令以一次性的 `ssh -n -o BatchMode=yes <ssh_alias> '<command>'` 方式执行（需要通过 stdin 管道传数据时省略 `-n`），不要发送到长期存在的交互式 shell。确需交互式 shell 时，每条会造成机器变更的命令前先在其中运行 `hostname`。
- `ssh_alias` 无法连接且条目设有 `tailscale_ssh_alias` 时，改用该别名，并加以说明。Tailscale 连接可能经由 DERP 中继，判定不可达前，连接超时至少留 30 秒。
- 若服务器已接受密钥后 SSH 停滞，SSH agent 可能在等待用户批准（如密码管理器中的确认）。应报告这一情况，不要判定主机不可达，并避免同时发起大量 SSH 连接。
