# Transfer Routes and Relay Hosts

## Slow Transfers

- Apply the machine entry’s package source rules. Read `hosts.yaml` and test mirrors in the target’s `trusted_sources` and hosts with `relay.enabled: true`. Use short tests that write no files, such as a ranged request to `/dev/null`.
- Give the measured rate and projected duration for the current route and each alternative, including the relay details below. Let the user choose the route. Keep the transfer running while waiting. If the user cannot be asked, keep the direct route and report the measurements.
- After switching sources or using a relay, verify integrity with a published checksum, the expected size or the package manager’s own verification.

## Relay Hosts

Use only hosts enabled for relay in `hosts.yaml` and follow each relay’s host rules.

- Speed tests and traffic usage checks on a relay are read-only checks and need no confirmation. They must write no files.
- Measure both legs, from the relay to the source and from the relay to the target, because the slower leg limits the transfer. Measure the relay-to-target leg over the alias the transfer will use, such as `tailscale_ssh_alias`.
- When offering a relay, give the recommended method and its traffic quota, used traffic, and remaining traffic, or say that usage is unknown. A relay counts the transfer against its quota in both directions unless `relay.traffic.counted_directions` says otherwise.
- Prefer downloading on the relay and copying back for large files that benefit from resuming. Prefer an SSH tunnel (`ssh -D` or `ssh -L`) for many small requests, such as dependency installs.
- Use a relay only after the user chooses it for the current transfer. That choice confirms downloading, writing, and deleting files inside its `relay.scratch_dir`, and opening SSH tunnels through it, for that transfer.
- The choice does not replace the relay's rules: it serves as their confirmation only for the actions above, such as `deleting_data` for files in `relay.scratch_dir`, and the rest of the rules still apply.
- Before downloading on a relay, check that `relay.scratch_dir` is on disk rather than a memory-backed filesystem such as `tmpfs`, and that it has enough free space for the transfer.
- Apply the host’s safety rules separately to all other machine changes, including installing software, writing outside `relay.scratch_dir` and starting services.
- Never place a long-lived private key that can log in to a relay on a machine the user does not control, such as a rented cloud instance. For such a target, have the relay connect to the target instead: start a reverse dynamic tunnel on the relay (`ssh -R <port> <target>`, which needs OpenSSH 7.6 or later on the relay), or download on the relay and push the files to the target.
- When the relay must log in to the target, keep the target's credentials only inside `relay.scratch_dir` with owner-only permissions, and pass them explicitly, such as with `ssh -i`. Keep the target's host key there too with `-o UserKnownHostsFile=`. Do not add either to the relay's `~/.ssh` or other configuration.
- Never start a service that listens on a public port of a relay. Reach any needed proxy through an SSH tunnel instead.
- Delete the transfer's files and credentials from `relay.scratch_dir` and close its tunnels when the transfer ends.
