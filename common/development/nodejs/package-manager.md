# Node.js Package Manager

- Default to `pnpm` for new Node.js projects. Use `pnpm create` or `pnpm dlx` to scaffold them.
- In an existing workspace, follow its `packageManager` field, lockfile, and CI configuration. Use that manager for the project's scripts. If these disagree, clarify before installing dependencies or changing lockfiles.
- Migrate package managers only when explicitly requested. Update the lockfile, manager declaration, and CI together; do not introduce a second lockfile for the same workspace. If the existing tool is prohibited or unavailable, report the checks not run rather than silently switching managers.
