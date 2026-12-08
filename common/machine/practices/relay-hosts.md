# Relay Hosts

Practices for carrying network transfers for another machine through a relay host, a host whose `hosts.yaml` entry sets `relay.enabled: true`. Follow them together with `~/agent-global-context/common/machine/AGENTS.md` and the relay's rules in `hosts.yaml`. When to consider a relay is described under Network Transfers in `~/agent-global-context/common/development/general/task-execution.md`.

- Speed tests and traffic usage checks on a relay are read-only checks and need no confirmation. They must write no files.
- Measure both legs, from the relay to the source and from the relay to the target, because the slower leg limits the transfer. Measure the relay-to-target leg over the alias the transfer will use, such as `tailscale_ssh_alias`.
- When offering a relay, give the recommended method and its traffic quota, used traffic, and remaining traffic, or say that usage is unknown. A relay counts the transfer against its quota in both directions unless `relay.traffic.counted_directions` says otherwise.
- Prefer downloading on the relay and copying back for large files that benefit from resuming. Prefer an SSH tunnel (`ssh -D` or `ssh -L`) for many small requests, such as dependency installs.
- Use a relay only after the user chooses it for the current transfer. That choice confirms downloading, writing, and deleting files inside its `relay.scratch_dir`, and opening SSH tunnels through it, for that transfer.
- The choice does not replace the relay's rules: it serves as their confirmation only for the actions above, such as `deleting_data` for files in `relay.scratch_dir`, and the rest of the rules still apply.
- Before downloading on a relay, check that `relay.scratch_dir` is on disk rather than a memory-backed filesystem such as `tmpfs`, and that it has enough free space for the transfer.
- Treat any other machine change on a relay like any machine change on that host, under Safety in `~/agent-global-context/common/machine/AGENTS.md`, including installing software, writing outside `relay.scratch_dir`, and starting services.
- Never place a long-lived private key that can log in to a relay on a machine the user does not control, such as a rented cloud instance. For such a target, have the relay connect to the target instead: start a reverse dynamic tunnel on the relay (`ssh -R <port> <target>`, which needs OpenSSH 7.6 or later on the relay), or download on the relay and push the files to the target.
- When the relay must log in to the target, keep the target's credentials only inside `relay.scratch_dir` with owner-only permissions, and pass them explicitly, such as with `ssh -i`. Keep the target's host key there too with `-o UserKnownHostsFile=`. Do not add either to the relay's `~/.ssh` or other configuration.
- Never start a service that listens on a public port of a relay. Reach any needed proxy through an SSH tunnel instead.
- Delete the transfer's files and credentials from `relay.scratch_dir` and close its tunnels when the transfer ends.
