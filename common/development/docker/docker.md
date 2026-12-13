# Docker & Docker Compose

These rules cover `Dockerfile`, `.dockerignore`, and Docker Compose files (`compose.yaml`, `docker-compose.yml`). For server port exposure, bindings, and service credentials, also follow `~/agent-global-context/common/development/general/deployment.md`.

## Dockerfile

- Use an explicit major or minor version tag for base images (such as `node:22-alpine` or `eclipse-temurin:21-jre`), and pin by digest (`@sha256:...`) when strict reproducibility is required; avoid floating tags like `latest`.
- Add a `.dockerignore` file to exclude `.git`, `.env`, local dependencies, and build outputs from the build context.
- Use multi-stage builds when compiling or bundling applications so compilers and intermediate caches stay out of the runtime image.
- Order instructions from least-frequently changed (OS packages, dependency manifests) to most-frequently changed (source code) to preserve layer caching, and clean package caches in the same `RUN` step.
- Never bake secrets, tokens, or `.env` files into image layers (`ARG`, `ENV`, `COPY`). When a build needs credentials for private dependencies, use BuildKit secret or SSH mounts (`RUN --mount=type=secret` or `RUN --mount=type=ssh`).

## Docker Compose

- Name new Compose files `compose.yaml` without the obsolete top-level `version:` field; keep existing filenames in existing projects unless migrating.
- Use explicit version tags (or digests when strict reproducibility is required) for third-party service images rather than `latest`.
- Follow the host or project directory convention for server deployments. If neither specifies a location, recommend `/srv/<stack>/`. If `hosts.yaml` does not declare the deployment root, confirm the location with the user before making changes on the host, as required by `~/agent-global-context/common/machine/AGENTS.md`. Keep legacy paths unless migrating during maintenance.
- Give each new stack its own directory containing `compose.yaml`, `.env`, `README.md`, and any bind-mounted subdirectories (such as `./data` or `./config`).
- Persist stateful data explicitly outside the container's writable layer. Follow existing host or project storage conventions. For new deployments without a convention, choose a **bind mount** (such as `./data`) or a **Docker named volume** based on UID/GID permissions, image initialization, backup and inspection needs, and the host OS. Briefly explain the choice. When migrating existing data or when the options involve significant trade-offs, explain the trade-offs and confirm the recommended approach with the user before proceeding.
- Keep real secrets and environment-specific values in a gitignored `.env` file rather than hardcoding them in `compose.yaml`; provide a `.env.example` with placeholders when the Compose file is tracked in Git.
- Set an explicit `restart` policy (such as `unless-stopped`) for long-running server services. Use bounded log rotation: rely on the Docker daemon's configured log limits when present, and otherwise configure logging in Compose (for example, `json-file` with `max-size` and `max-file`).
- Add a `healthcheck` when another service uses `depends_on` with `condition: service_healthy` or when container readiness needs explicit verification.
