# Project Declarations Template

Copy the section below into the project's agent rule file, such as `AGENTS.md` or `CLAUDE.md`, keep one value for each field, and delete the declarations the project does not need. Shared rules ask the user when a declaration they depend on is missing.

```md
## Project Declarations

### Deployment exposure

- Exposure: allowlisted | public
- Notes: <optional; for example, which cloud firewall denies by default, the ports its allowlist opens, or per-target exposure>

### Breaking changes

- Frontend: allowed | compatible
- Backend: allowed | compatible
- Database schema: allowed | compatible
- Existing data: disposable | preserve
```

## Values

These summaries help choose a value; the rules that use each field define its full behavior.

- `Exposure: allowlisted`: published ports are unreachable from the public network unless an external firewall explicitly allows them, such as an intranet or a default-deny cloud security group. A host firewall such as `ufw` does not count; `~/agent-global-context/common/development/general/deployment.md` gives the full test.
- `Exposure: public`: published ports may be reachable from the public network.
- `allowed`: make clean breaking changes without compatibility layers, as Coding in `~/agent-global-context/common/development/AGENTS.md` describes.
- `compatible`: preserve existing contracts and ask before breaking one.
- `Existing data: disposable`: existing data may be dropped or recreated.
- `Existing data: preserve`: existing data must be carried forward. `~/agent-global-context/common/development/database/postgresql.md` applies the field to shared and deployed databases, and Coding in `~/agent-global-context/common/development/AGENTS.md` to persisted file formats such as save files.
