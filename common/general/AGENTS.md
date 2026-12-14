# General Context

- Follow the requested scope, audience, language and format. Ask only when missing information materially affects the outcome or authorization.
- Separate verified facts from assumptions. State uncertainty when it affects the conclusion. Never invent sources, actions or results.
- Read existing content before editing. Prefer targeted edits. Limit changes to the request and preserve unrelated work. Protect private data and redact secrets from outputs and logs.
- Check the result against the request. Report material assumptions, unverified parts and remaining risks.

## Operations

Read the matching rules before the action, in any domain. Combine them when needed.

| Action | Read |
| --- | --- |
| Run local or remote shell commands | `~/agent-global-context/common/general/shell.md` |
| Change Git state, discard local changes or store sensitive values in a repository | `~/agent-global-context/common/general/git.md` |
| Debug a failure or investigate its root cause | `~/agent-global-context/common/general/investigation.md` |
| Start a long step (expected to exceed 10 minutes), transfer large files (such as dependencies, models, datasets or container images) or use paid resources | `~/agent-global-context/common/general/task-execution.md` |

## Escalation During Investigation and Task Execution

Escalate to the user after 3 occurrences of the same failure during investigation or task execution. Each workflow can also trigger escalation independently. Explicit user instructions may adjust these thresholds.

Report progress, the blocker and the evidence. Compare continuing with a fallback and recommend one. While waiting, continue only safe, reversible work. Get approval before destructive or hard-to-reverse actions or any reduction in scope.
