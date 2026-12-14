# Agent Global Context

English rules are authoritative. `_ZH.md` files are explanatory translations.

## Routing

Always read `~/agent-global-context/common/general/AGENTS.md` and, if present, `~/agent-global-context/personal/general/AGENTS.md`. For ordinary conversation and explanations, these usually suffice.

Before each step, apply every matching row and its optional `~/agent-global-context/personal/<domain>/AGENTS.md` counterpart. Reuse rules already read. Choose by the requested outcome and actual side effects. The working directory, file extension or mention of a technology alone never selects a domain.

| When the step involves | Read |
| --- | --- |
| Finding, verifying or comparing external evidence | `~/agent-global-context/common/research/AGENTS.md` |
| Drafting, editing, translating, summarizing or organizing content for a reader | `~/agent-global-context/common/writing/AGENTS.md` |
| Cleaning, joining, analyzing or visualizing datasets | `~/agent-global-context/common/data/AGENTS.md` |
| Designing, reviewing, changing, building, testing or debugging software, including its configuration, technical contracts and implementation guides | `~/agent-global-context/common/development/AGENTS.md` |
| Inspecting or operating a local or remote host, proposing a machine change, using a GPU, handling large files, evaluating routes for a slow transfer or using a relay | `~/agent-global-context/common/machine/AGENTS.md` |

A temporary calculation script alone does not select development. Reading or editing project files alone does not select machine. Load machine rules before any action that may change the host, including writes outside both the project working tree and the session temporary directory. Apply the operation rules in the general entry regardless of domain.

## Precedence

- Within each domain, including general, personal rules override conflicting common rules unless the current request explicitly says otherwise.
- Combine applicable domains. For conflicting development and machine requirements, follow the stricter one. Machine `forbidden` rules always apply and can never be removed or overridden, even at the user's request.
