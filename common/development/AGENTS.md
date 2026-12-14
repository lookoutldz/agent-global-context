# Development Context

These rules describe common software development practices. English rule files are authoritative; Chinese counterparts are explanatory translations.

If entering here directly, first read `~/agent-global-context/common/general/AGENTS.md` and, if present, `~/agent-global-context/personal/general/AGENTS.md`. Apply their operation rules as needed.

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

Apply the relevant sections to software development work.

### Coding

- Follow the repository's existing structure, naming, formatting, and dependency conventions.
- Ask the user before adding a package repository or registry that the project does not already use, such as a Maven repository in a build script or a registry in `.npmrc`.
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
