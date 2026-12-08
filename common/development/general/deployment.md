# Deployment

These rules apply to deployment configuration for servers, such as Docker, Docker Compose, CI deployment, or infrastructure configuration. They do not apply to configuration used only on a developer workstation; when one file serves both, apply them. Where personal or library-specific rules require stronger credentials, follow the stricter rule.

## Exposure Declaration

Choose defaults from the project's `Deployment exposure` declaration, as described under Project Declarations in `~/agent-global-context/common/development/AGENTS.md`. Exposure describes whether a published host port is reachable from the public network without an explicit firewall rule; it does not depend on whether the server has a public IP.

- `allowlisted`: published ports are unreachable from the public network unless an external firewall explicitly allows them, such as an intranet or a cloud security group that denies by default.
- `public`: published ports may be reachable from the public network, such as a VPS without a default-deny cloud firewall. A host firewall such as `ufw` or `firewalld` does not make a target `allowlisted`, because Docker publishes ports through its own iptables rules that bypass it. A host behind IPv4 NAT is also `public` when a published port is reachable over a public IPv6 address.

If the project deploys to targets with different exposure, apply the declaration of the target being changed.

## Allowlisted Defaults

Favor easy operation and debugging over hardening:

- Bind every published host port to `0.0.0.0` so services are reachable from the intranet for debugging; do not restrict bindings to `127.0.0.1`.
- Use simple, fixed credentials such as `postgres` / `postgres` for PostgreSQL, and let applications connect with that account. These fixed credentials may be written directly in deployment configuration; keep real third-party secrets, such as API keys, SMTP passwords, and tokens, in `.env`.
- Run Redis without a password, and make application Redis password settings optional.
- Do not add security hardening the user did not request, such as random generated passwords, separate least-privilege accounts, authentication on internal services, or loopback-only bindings.
- If the declaration's `Notes` list ports that the firewall allowlist opens, and a service without a password or with fixed credentials uses one of them, point it out in one line instead of changing the configuration.

## Public Defaults

Follow any stricter requirements from the user or project. Otherwise:

- Publish only ports that clients must reach. Do not publish internal services such as databases and Redis; when a host port is needed for administration, bind it to `127.0.0.1`.
- Do not use default or well-known credentials. Read service credentials from `.env`, and require a password for Redis.
- Keep administration and debugging endpoints off published ports unless the user requests otherwise.
