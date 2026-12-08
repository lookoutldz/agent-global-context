# API

- Use HTTP methods and status codes consistently. Prefer resource-oriented endpoints, but use clear operation endpoints when they better match the user action.
- Use dedicated DTOs for structured business payloads and validate request DTOs at the API boundary. Do not invent DTOs for absent bodies, files, or streams. Return stable, actionable errors.
- Keep API DTOs separate from persistence entities and internal domain models; never bind or return persistence entities as request or response bodies.
- Paginate collection endpoints that can grow beyond a small, enforced bound.
- Breaking API changes follow the `Backend` field of the project's `Breaking changes` declaration, as Coding in `~/agent-global-context/common/development/AGENTS.md` describes. Where it is `allowed`, do not add legacy aliases, dual fields, or versioned compatibility layers. Where it is `compatible`, keep existing endpoints and fields working and add new behavior additively.
