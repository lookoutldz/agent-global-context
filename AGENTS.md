# Agent Global Context

This file is the root entry point for shared agent rules under `~/agent-global-context/`. English rule files are authoritative; `_ZH.md` files are explanatory translations.

## Context Layers

- `common/`: reusable general rules for software development and machine operations.
- `personal/`: optional user-specific overrides and local machine configuration (gitignored in this repository).

## Rule Precedence

- Within the same domain, rules under `~/agent-global-context/personal/` take precedence over conflicting rules under `~/agent-global-context/common/`, unless the current request explicitly states otherwise. Machine `forbidden` rules are an exception and cannot be removed or overridden even when requested.
- When a task both changes software and operates a machine, follow development rules and machine rules together. Where they differ, follow the stricter one.

## Development Context

Read when working on any software project:

- `~/agent-global-context/common/development/AGENTS.md`
- If it exists, also read `~/agent-global-context/personal/development/AGENTS.md`.

## Machine Context

Read when a task may inspect, configure, or operate local or remote machines:

- `~/agent-global-context/common/machine/AGENTS.md`
- If it exists, also read `~/agent-global-context/personal/machine/AGENTS.md`.
