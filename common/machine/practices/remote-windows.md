# Remote Windows Hosts

Practices for operating Windows hosts over SSH. Follow them together with `~/agent-global-context/common/machine/AGENTS.md` and the target host's rules in `~/agent-global-context/personal/machine/hosts.yaml`, where its aliases, directories, and notes are declared.

## Remote Shell

- Windows OpenSSH starts `cmd.exe` unless its default shell was changed. Before the first command, check which shell answers, for example with `echo $0`, which prints a bash path only under Git Bash. The rules below assume Git Bash; for another shell, write commands in its own syntax.
- When the remote SSH shell is Git Bash (MINGW64), write remote commands in POSIX bash and use POSIX drive paths (`/c/...`, `/d/...`).
- MSYS rewrites arguments that start with `/` or contain POSIX paths. Prefix Windows-native tools that take `/flag` arguments or container volume mounts (such as `icacls`, `schtasks`, `taskkill`, or `docker run -v`) with `MSYS_NO_PATHCONV=1` to keep flags and container target paths intact; when a host path must be passed in Windows format, convert that host path explicitly with `cygpath -w` while keeping `MSYS_NO_PATHCONV=1` on the command.
- Windows-native tools on Chinese-locale hosts often print GBK; pipe their output through `iconv -f GBK -t UTF-8 -c` before reading it. `wsl.exe` prints UTF-16LE.
- For Windows-only queries from bash, call `powershell -NoProfile -Command "..."` and escape `$` so bash does not expand it.

## Long-Running Processes

- Processes started from an SSH session on Windows may be killed when the session closes. When a detached job does not survive a disconnect, launch it through Task Scheduler (`schtasks`), and delete the scheduled task when the job ends. Creating and deleting the task change scheduled tasks, so confirm them first when the host's rules list `modifying_scheduled_tasks`.
- When `rsync` is unavailable, transfer files with `scp` and archive many small files with `tar` first.
