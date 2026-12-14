# Git

- Keep each commit focused on one coherent change.
- Do not commit secrets, generated build output, or unrelated local changes.
- Keep local sensitive values in files excluded from Git, using the project's existing mechanism or, when it has none, a `.env` file.
- Use clear commit messages that describe the purpose of the change.
- Get explicit approval before rewriting history that has been pushed or shared, such as with rebase, reset, amend, or force-push, and before discarding uncommitted changes, such as with `git reset --hard` or `git checkout -- <path>`.
- Review the staged diff and run relevant checks before committing.
