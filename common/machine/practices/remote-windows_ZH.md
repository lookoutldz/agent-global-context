# 远程 Windows 主机

通过 SSH 操作 Windows 主机的通用实践，与 `~/agent-global-context/common/machine/AGENTS.md` 及 `~/agent-global-context/personal/machine/hosts.yaml` 中目标主机的规则一并遵循，该主机的别名、目录和注意事项都声明在那里。

## 远程 Shell

- 除非修改过默认 shell，Windows OpenSSH 启动的是 `cmd.exe`。发送第一条命令前，先确认应答的是哪个 shell，例如用 `echo $0`，只有 Git Bash 会输出 bash 路径。以下规则假定为 Git Bash；其他 shell 按其自身语法编写命令。
- 远程默认 shell 为 Git Bash（MINGW64）时，按 POSIX bash 编写命令，盘符路径使用 `/c/...`、`/d/...`。
- MSYS 会把以 `/` 开头或包含 POSIX 路径的参数改写成 Windows 路径。调用带 `/flag` 参数或容器目录映射的原生 Windows 工具（例如 `icacls`、`schtasks`、`taskkill` 或 `docker run -v`）时，在命令前加 `MSYS_NO_PATHCONV=1` 以保留参数和容器目标路径原样；需要以 Windows 路径传入宿主机路径时，先用 `cygpath -w` 手动转换宿主机路径，同时对该命令保留 `MSYS_NO_PATHCONV=1`。
- 中文区域设置的 Windows 主机上，原生工具通常输出 GBK，读取前用 `iconv -f GBK -t UTF-8 -c` 转码。`wsl.exe` 输出 UTF-16LE。
- 只能在 Windows 下完成的查询，从 bash 调用 `powershell -NoProfile -Command "..."`，并转义 `$`，避免被 bash 展开。

## 长时间运行的进程

- Windows 上从 SSH 会话启动的进程可能在会话关闭时被结束。分离运行的任务在断开连接后无法存活时，通过任务计划程序（`schtasks`）启动，并在任务结束后删除该计划任务。创建和删除计划任务属于修改计划任务，主机规则列有 `modifying_scheduled_tasks` 时须先确认。
- 主机未安装 `rsync` 时使用 `scp` 传文件，大量小文件先用 `tar` 打包再传。
