# Shell 命令

- 禁止在前台无界运行不会自行退出的命令（例如 `tail -f`、`watch`、`entr`、`journalctl -f`、`docker logs -f`、不加 `-d` 的 `docker compose up`、开发服务器或隧道）。确需启动常驻服务（如用于测试的开发服务器或端口转发）时，使用工具自带的后台/守护模式，或以脱离方式运行并彻底重定向全部标准流（`</dev/null >logfile 2>&1`）、记录 PID，并在任务结束后清理临时进程。查看日志或等待就绪时，改用有界命令（`tail -n 200`、`docker logs --tail 200`、`timeout`、`grep -m 1` 或有限次健康检查）。
- 禁止运行会阻塞等待 TTY 或交互式输入的命令（例如 `sudo`、`npm login`、`gh auth login`、`aws configure`、`docker exec -it`、`vim` 或 `nano`）；确需交互操作时，直接给出确切命令让用户执行。
- 主动消除隐式交互提示、分页器、watch 模式与无超时网络等待：禁用分页器（`PAGER=cat`、`GIT_PAGER=cat`、`--no-pager`），传入非交互与单次运行标志（`CI=true`、`DEBIAN_FRONTEND=noninteractive`、`-y`、`--yes`、`vitest run`），并为网络命令显式设置超时（`curl --connect-timeout 10 --max-time 60`、`ssh -n -o BatchMode=yes -o ConnectTimeout=10`）。
- 预计超过 2 分钟的命令在后台运行，并重定向全部标准流（`</dev/null >logfile 2>&1`）。子进程继承 stdout 或 stderr 会让工具一直等待 EOF。
- 命令超时后，先阅读已产生的输出，再决定下一步（延长超时、改用非交互写法或终止）；不要原样盲目重跑同一个超时命令。
- 报告失败或卡住时，附上已脱敏的相关报错原文并说明具体原因（如网络停滞、等待输入、进程未退出或计算量过大），不要只描述现象。
