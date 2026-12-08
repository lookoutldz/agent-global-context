# Machine Context

This file is the entry point for machine-specific context. Its companion files are expected at `~/agent-global-context/common/machine/`.

## Rule Precedence

When a task also changes software, follow `~/agent-global-context/common/development/AGENTS.md` together with these rules. Where they differ, follow the stricter one.

Personal overrides in `~/agent-global-context/personal/machine/AGENTS.md`, when present, take precedence over conflicting rules in this directory unless the current request explicitly states otherwise, except that `forbidden` rules cannot be removed or overridden.

## Hosts

`~/agent-global-context/personal/machine/hosts.yaml` lists the machines the agent may operate, including the one it runs on. A host's rules are the file's `defaults` together with that host's own entry. An entry's `forbidden`, `confirm_before`, and `trusted_sources` add to those in `defaults` and never remove any of them. A host not listed in `hosts.yaml` follows `defaults`.

- Read `hosts.yaml` before proposing or performing a machine change. If it is absent, allow only read-only checks and ask the user for it.
- The machine the session runs on is the entry whose `machine_id` matches the live machine ID: `IOPlatformUUID` from `ioreg -rd1 -c IOPlatformExpertDevice` on macOS, the `MachineGuid` value under `HKLM\SOFTWARE\Microsoft\Cryptography` on Windows, and `/etc/machine-id` on Linux. Do not identify a machine by its hostname, which can change on its own.
- If no entry matches, or the session runs inside a container (`/.dockerenv` or `/run/.containerenv`) or WSL (`WSL_DISTRO_NAME`), say which machine the session runs on and treat it as a host not listed in `hosts.yaml`. A container or WSL is not the host around it, even when its machine ID matches that host's entry.
- When the session runs inside an SSH session (`SSH_CONNECTION`), the entry that matches the machine ID still applies. Say which host the session runs on, since it is not the machine the user is sitting at.
- Do not infer facts that an entry does not state; check them live.
- Never store secrets, credentials, tokens, or private keys in `hosts.yaml`.

Read these practices when the task needs them:

- Running local or remote shell commands (non-interactive flags, timeouts, and background redirection): Shell Commands in `~/agent-global-context/common/development/AGENTS.md`.
- Long-running steps (more than 10 minutes), large transfers, or paid resources: `~/agent-global-context/common/development/general/task-execution.md`.
- Operating a Windows host over SSH: `~/agent-global-context/common/machine/practices/remote-windows.md`.
- Running GPU workloads: `~/agent-global-context/common/machine/practices/gpu-jobs.md`.
- Downloading or storing models, datasets, large package caches, or other large files: `~/agent-global-context/common/machine/practices/large-files.md`.
- Considering or using a relay host for a network transfer: `~/agent-global-context/common/machine/practices/relay-hosts.md`.

## Machine Changes

A machine change is any action that alters a host outside a project's working tree, including installing, upgrading, or removing software; changing system or user configuration, services, scheduled tasks, users, permissions, environment variables, network, firewall, or SSH settings; and creating or deleting Docker containers, images, volumes, or networks. Editing files inside a project's working tree, running the project's own build, test, and dependency-install commands (limited to project artifacts, project dependencies or caches, and ephemeral resources such as containers that those commands create and remove themselves), and writing files in the session's temporary directory are not machine changes. Actual side effects take precedence over command names: if a build, test, or install command modifies or deletes pre-existing host configuration or resources outside the working tree, treat it as a machine change subject to the target host's `forbidden` and `confirm_before` rules.

## Safety

- Never perform an operation listed under `forbidden`, whatever command achieves it, even when the user confirms it.
- Before a machine change listed under `confirm_before`, get the user's explicit confirmation for that host and action. On a host with `read_only: true`, or one not listed in `hosts.yaml`, confirm every machine change first. These confirmations cover machine changes only; work inside a project's working tree follows the development rules.
- Before any machine change, name the host by its `id` and state the action.
- Put files in the directories that the entry declares under `directories`. When the task needs a directory the entry does not declare, ask the user once where it is instead of choosing one. Models, caches, and other tool data follow `~/agent-global-context/common/machine/practices/large-files.md` instead.
- Install software with the entry's `package_manager`, after checking whether a usable version already exists, including through version managers such as sdkman, fnm, mise, or pyenv.
- Use only package sources, mirrors, and proxies that the host already has configured or that its rules list under `trusted_sources`. Ask the user before adding or switching to any other source.
- Follow the entry's `notes`.
- Do not stop or kill processes the agent did not start without the user's approval.

## Remote Hosts

- Run remote commands as one-shot `ssh -n -o BatchMode=yes <ssh_alias> '<command>'` calls (omit `-n` when piping stdin) instead of sending them to a long-lived interactive shell. When an interactive shell is needed, run `hostname` in it before each command that makes a machine change.
- If `ssh_alias` cannot connect and the entry has `tailscale_ssh_alias`, use that alias instead and say so. A Tailscale connection may go through a DERP relay, so allow a connect timeout of at least 30 seconds before treating it as unreachable.
- If SSH stalls after the server accepts the key, the SSH agent may be waiting for the user's approval, such as in a password manager. Report that instead of treating the host as unreachable, and avoid opening many SSH connections at once.
