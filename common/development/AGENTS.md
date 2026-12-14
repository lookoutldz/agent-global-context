# Development Context

## Project Declarations

Some rules depend on facts that only the user knows. Read them from a `Project Declarations` section in the project's own agent rule file, such as `AGENTS.md` or `CLAUDE.md`. A template is at `~/agent-global-context/common/development/templates/project-declarations.md`.

`Deployment exposure` determines server deployment defaults. `Breaking changes` governs compatibility and data retention below.

Explicit instructions in the current request override project declarations. Read-only reviews do not require filling in missing fields. When a change depends on a missing field, apply these rules.

- Ask before making that change. Ask once per missing field per session and reuse the answer for the rest of the session.
- Suggest recording the answer in the project rule file and offer the matching template snippet. Write it to the file only with the user's approval.
- If the user cannot be asked, do not make changes that depend on the missing declaration; finish the other work and report what was held.

### Compatibility and Data Retention

Unless the current request specifies a policy, resolve each contract in the following order. Use the result across all stack-specific rules.

1. Treat contracts with consumers outside the repository, such as published libraries or public APIs, as `compatible` even if the project allows breaking changes.
2. For other contracts use the applicable field. HTTP APIs use `Backend`, client code uses `Frontend`, and database structure uses `Database schema`. Map library APIs, CLI options and configuration formats to the client or backend that owns them. Handle missing fields as above.

- With `allowed`, prefer a clean break. Update known callers and remove obsolete code and compatibility shims.
- With `compatible`, preserve existing contracts and ask before breaking one.
- Resolve `Existing data` separately for database contents and persisted files such as saves. With `preserve`, carry data forward. With `disposable`, data may be dropped or recreated. Permission to change a schema does not grant permission to discard data.

## General

Apply the relevant sections to software development work.

### Coding

- Follow the repository's existing structure, naming, formatting, and dependency conventions.
- Ask the user before adding a package repository or registry that the project does not already use, such as a Maven repository in a build script or a registry in `.npmrc`.
- Keep changes focused on the requested behavior; do not refactor unrelated code.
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

Match the subject of the current design, review, implementation, build, test or debugging step. Read all matching rules, including for read-only reviews. A technology’s presence in the project alone does not qualify. Before running a command, include the build tool or package manager it uses.

| Area | Applies to | File |
| --- | --- | --- |
| Deployment | Server deployment configuration, including CI and infrastructure | `~/agent-global-context/common/development/general/deployment.md` |
| Docker & Compose | `Dockerfile`, `.dockerignore` or Compose configuration | `~/agent-global-context/common/development/docker/docker.md` |
| Java | Java code or language conventions | `~/agent-global-context/common/development/java/java.md` |
| Kotlin | Kotlin code or language conventions | `~/agent-global-context/common/development/kotlin/kotlin.md` |
| Spring Boot Core | Spring Boot application structure, components, transactions or configuration | `~/agent-global-context/common/development/spring-boot/architecture.md` |
| HTTP API | HTTP API contracts or handlers. For page rendering alone, use the template rules instead | `~/agent-global-context/common/development/api/http-api.md` |
| Spring Data JPA | Spring Data JPA mappings, repositories or queries | `~/agent-global-context/common/development/spring-boot/jpa.md` |
| PostgreSQL | PostgreSQL schemas, queries or migrations | `~/agent-global-context/common/development/database/postgresql.md` |
| Gradle | Gradle builds, dependencies, configuration or task execution | `~/agent-global-context/common/development/gradle/gradle.md` |
| Node.js Package Manager | Node.js package management, including scaffolding, dependencies, lockfiles and running project scripts | `~/agent-global-context/common/development/nodejs/package-manager.md` |
| Thymeleaf | Server-rendered Thymeleaf templates | `~/agent-global-context/common/development/frontend/thymeleaf.md` |
| Static Web | HTML, CSS or browser JavaScript without a frontend framework | `~/agent-global-context/common/development/frontend/static-web.md` |
| React | React components, state or application behavior | `~/agent-global-context/common/development/frontend/react.md` |
| Vue | Vue components, state or application behavior | `~/agent-global-context/common/development/frontend/vue.md` |
| Godot | Godot projects, scenes, scripts or assets | `~/agent-global-context/common/development/godot/godot.md` |
