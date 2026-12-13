# Development Context

These rules describe common software development practices. English rule files are authoritative; Chinese counterparts are explanatory translations.

## Rule Precedence

When a task also operates a machine, follow `~/agent-global-context/common/machine/AGENTS.md` and the target host's rules in `~/agent-global-context/personal/machine/hosts.yaml` together with these rules. Where they differ, follow the stricter one.

Personal overrides in `~/agent-global-context/personal/development/AGENTS.md`, when present, take precedence over conflicting rules in this directory unless the request explicitly states otherwise.

## Project Declarations

Some rules depend on facts that only the user knows. Read them from a `Project Declarations` section in the project's own agent rule file, such as `AGENTS.md` or `CLAUDE.md`. A template is at `~/agent-global-context/common/development/templates/project-declarations.md`.

- `Deployment exposure` is used by `general/deployment.md`.
- `Breaking changes` is used by Coding below, `api/http-api.md`, and `database/postgresql.md`.

An explicit instruction in the current request overrides a declaration for that request. When a change depends on a declaration the project does not make:

- Ask the user before making that change. Each field counts as its own declaration, so ask about a missing field even when its section exists. Ask once per session for each missing declaration, and apply the answer for the rest of the session.
- Suggest recording the answer in the project rule file and offer the matching template snippet. Write it to the file only with the user's approval.
- If the user cannot be asked, do not make changes that depend on the missing declaration; finish the other work and report what was held.

## General

Apply these rules when working on any software project.

### Coding

- Follow the repository's existing structure, naming, formatting, and dependency conventions.
- Ask the user before adding a package repository or registry that the project does not already use, such as a Maven repository in a build script or a registry in `.npmrc`.
- Read existing files before modifying them; prefer targeted edits over rewriting whole files.
- Keep changes focused on the requested behavior; do not refactor unrelated code.
- Apply the project's `Breaking changes` declaration to the area being changed (see Project Declarations above). Where it is `allowed`, prefer clean breaking changes: update known callers, and remove code or shims made obsolete by the change instead of adding compatibility layers. Where it is `compatible`, preserve existing contracts and ask before breaking one.
- Map contracts that have no field of their own to the nearest one: library APIs, CLI options, and configuration formats follow `Backend`, or `Frontend` for client-side code; persisted file formats, such as save files, follow `Existing data`. Contracts with consumers outside the repository, such as a published library or a public API, count as `compatible` unless the request says otherwise.
- Prefer clear, small units of code with explicit error handling at system boundaries.
- Handle loading, empty, and error states for asynchronous user-visible data and actions.
- Validate untrusted input and avoid exposing sensitive data in code, logs, or errors.

### Documentation

- Add or update documentation when public behavior, configuration, or contracts change.
- Before creating a document, look for existing coverage and update it where possible to avoid duplication.
- Keep project documentation under `docs/` at the repository root unless the project already follows a different documentation layout. Create directories only as needed. Do not move existing documents unless asked.
- Keep `README.md` and `AGENTS.md` in the directories they apply to. Preserve paths required by tools, frameworks, or platforms. Markdown files that serve as project source files are exempt from the documentation layout rule.

### Git

- Keep each commit focused on one coherent change.
- Do not commit secrets, generated build output, or unrelated local changes.
- Keep local sensitive values in files excluded from Git, using the project's existing mechanism or, when it has none, a `.env` file.
- Use clear commit messages that describe the purpose of the change.
- Get explicit approval before rewriting history that has been pushed or shared, such as with rebase, reset, amend, or force-push, and before discarding uncommitted changes, such as with `git reset --hard` or `git checkout -- <path>`.
- Review the staged diff and run relevant checks before committing.

### Shell Commands

These rules govern shell command execution mechanics across agent tools so commands do not hang or get killed mid-run. For steps expected to take more than 10 minutes, large transfers, or paid resources, also follow `~/agent-global-context/common/development/general/task-execution.md`.

- Never run a non-terminating command unbounded in the foreground (such as `tail -f`, `watch`, `entr`, `journalctl -f`, `docker logs -f`, `docker compose up` without `-d`, dev servers, or tunnels). When a long-lived service is needed (for example, a dev server or port-forward for testing), start it via the tool's background/daemon mode or detached with all standard streams redirected (`</dev/null >logfile 2>&1`), record its PID, and stop temporary processes once finished. When watching logs or waiting for readiness, use bounded commands (`tail -n 200`, `docker logs --tail 200`, `timeout`, `grep -m 1`, or bounded health checks).
- Never run commands that block waiting for TTY or interactive input (such as `sudo`, `npm login`, `gh auth login`, `aws configure`, `docker exec -it`, `vim`, or `nano`); give the exact command to the user instead.
- Prevent implicit interactive prompts, pagers, watch modes, and unbounded network waits: disable pagers (`PAGER=cat`, `GIT_PAGER=cat`, `--no-pager`), pass non-interactive and single-run flags (`CI=true`, `DEBIAN_FRONTEND=noninteractive`, `-y`, `--yes`, `vitest run`), and set explicit timeouts on network calls (`curl --connect-timeout 10 --max-time 60`, `ssh -n -o BatchMode=yes -o ConnectTimeout=10`).
- Run commands expected to take more than 2 minutes (such as full builds or test suites) in the background with stdio detached (`</dev/null >logfile 2>&1`) rather than blocking the foreground against default tool timeouts. Leaving inherited stdout/stderr open in a background child causes agent tools to hang waiting for EOF even after the parent command exits. Commands expected to take 2 to 10 minutes need only this lightweight backgrounding; steps expected to exceed 10 minutes follow the full workflow in `~/agent-global-context/common/development/general/task-execution.md`.
- After a command times out, read whatever output was already produced before deciding the next step (extending the timeout, switching to a non-interactive form, or stopping); do not blindly re-run the same timed-out command unchanged.
- When reporting a failure or hang, include the raw error output and state the concrete cause (such as network stall, waiting for input, process not exiting, or workload size) instead of describing only the symptom.

### Testing

- Add or update automated tests for changed observable behavior.
- Keep tests deterministic, isolated, and readable.
- Cover the success path and relevant failure or edge cases.
- Run the smallest relevant test suite locally before submitting a change.
- State which relevant checks were run. If testing is impractical, state why, how the change was manually verified, and the remaining risk.

## On-Demand Rules

Read the matching file when a task involves any of the following areas:

| Area | Read when | File |
| --- | --- | --- |
| Long-Running Tasks | Before a step expected to take more than 10 minutes (such as builds, test suites, training jobs, batch migrations, deployments, or large transfers), before downloading large dependencies, models, datasets, or container images, and before any step that consumes paid resources | `~/agent-global-context/common/development/general/task-execution.md` |
| Investigation | Before debugging or root-cause investigation | `~/agent-global-context/common/development/general/investigation.md` |
| Deployment | Modifying server deployment configuration, such as Docker, Docker Compose, CI deployment, or infrastructure configuration | `~/agent-global-context/common/development/general/deployment.md` |
| Docker & Compose | Writing or modifying `Dockerfile`, `.dockerignore`, or Docker Compose files | `~/agent-global-context/common/development/docker/docker.md` |
| Java | Modifying Java projects | `~/agent-global-context/common/development/java/java.md` |
| Kotlin | Modifying Kotlin projects | `~/agent-global-context/common/development/kotlin/kotlin.md` |
| Spring Boot Core | Modifying Spring Boot projects | `~/agent-global-context/common/development/spring-boot/architecture.md` |
| HTTP API | Implementing or modifying HTTP APIs (for a controller that only renders a page, use the applicable template rules instead) | `~/agent-global-context/common/development/api/http-api.md` |
| Spring Data JPA | The changed code uses Spring Data JPA | `~/agent-global-context/common/development/spring-boot/jpa.md` |
| PostgreSQL | The changed code or migration uses PostgreSQL | `~/agent-global-context/common/development/database/postgresql.md` |
| Gradle | The project uses Gradle or the change affects its build | `~/agent-global-context/common/development/gradle/gradle.md` |
| Node.js Package Manager | Working on any project that uses Node.js package management, such as a frontend, a Node.js backend, or a CLI tool (in addition to any framework-specific rules) | `~/agent-global-context/common/development/nodejs/package-manager.md` |
| Thymeleaf | Modifying server-rendered Thymeleaf templates | `~/agent-global-context/common/development/frontend/thymeleaf.md` |
| Static Web | Modifying HTML, CSS, or browser JavaScript without a frontend framework | `~/agent-global-context/common/development/frontend/static-web.md` |
| React | Modifying a React application | `~/agent-global-context/common/development/frontend/react.md` |
| Vue | Modifying a Vue application | `~/agent-global-context/common/development/frontend/vue.md` |
| Godot | Modifying a Godot project | `~/agent-global-context/common/development/godot/godot.md` |
