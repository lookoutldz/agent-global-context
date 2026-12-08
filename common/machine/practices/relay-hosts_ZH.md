# 中转主机

经由中转主机（`hosts.yaml` 中设置了 `relay.enabled: true` 的主机）为其他机器中转网络传输时的实践，与 `~/agent-global-context/common/machine/AGENTS.md` 及 `hosts.yaml` 中该中转主机的规则一并遵循。何时考虑使用中转主机，见 `~/agent-global-context/common/development/general/task-execution.md` 中的网络传输规则。

- 在中转主机上测速和查询流量用量属于只读检查，无需确认，且不得写入任何文件。
- 两段都要测：中转主机到源、中转主机到目标，较慢的一段决定传输速度。中转主机到目标这一段，按本次传输实际使用的别名（如 `tailscale_ssh_alias`）测速。
- 提供中转主机作为选项时，给出建议的中转方式，以及其流量额度、已用流量和剩余流量；无法获取用量时说明未知。除非 `relay.traffic.counted_directions` 另有说明，中转主机的流量按进出两个方向计入额度。
- 需要断点续传的大文件，优先在中转主机上下载后再传回。大量小请求（如安装依赖）优先使用 SSH 隧道（`ssh -D` 或 `ssh -L`）。
- 只有用户为本次传输选定某个中转主机后，才能使用它。该选择即视为确认本次传输可以在其 `relay.scratch_dir` 内下载、写入和删除文件，并经由它建立 SSH 隧道。
- 用户的选择不能代替中转主机的规则：它只对上述操作充当这些规则要求的确认（如删除 `relay.scratch_dir` 中的文件所需的 `deleting_data` 确认），规则的其余要求仍然适用。
- 在中转主机上下载前，确认 `relay.scratch_dir` 位于磁盘上而非 `tmpfs` 等内存文件系统，且剩余空间足够本次传输。
- 中转主机上的其他任何机器变更，与该主机上的其他机器变更一样，按 `~/agent-global-context/common/machine/AGENTS.md` 中的安全规则处理，包括安装软件、在 `relay.scratch_dir` 之外写入文件以及启动服务。
- 不得把能登录中转主机的长期私钥放到用户无法完全控制的机器上，例如租用的云实例。目标是这类机器时，改由中转主机连接目标：在中转主机上建立反向动态隧道（`ssh -R <port> <target>`，要求中转主机的 OpenSSH 不低于 7.6），或在中转主机上下载后推送到目标。
- 中转主机需要登录目标时，目标的登录凭据只能放在 `relay.scratch_dir` 内并设置为仅所有者可读写，使用时显式指定（如 `ssh -i`）。目标的主机密钥也通过 `-o UserKnownHostsFile=` 保存在该目录内。两者都不得写入中转主机的 `~/.ssh` 或其他配置。
- 不得在中转主机上启动监听公网端口的服务；需要代理时，改为经 SSH 隧道访问。
- 传输结束后，删除本次传输在 `relay.scratch_dir` 中的文件和凭据，并关闭其隧道。
