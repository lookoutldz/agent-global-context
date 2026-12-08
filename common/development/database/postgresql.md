# PostgreSQL

- Manage schema changes through version-controlled migrations.
- Breaking schema changes follow the `Database schema` field of the project's `Breaking changes` declaration. Plan deployment order when needed.
- Never edit a migration that has been applied to a shared or deployed database; fix it with a new forward migration instead of requiring down scripts. A migration that failed and was rolled back was never applied and may be corrected in place.
- Migrations that drop or rewrite existing data follow the `Existing data` declaration. Where it is `preserve`, migrate the data forward and state the data impact before running a migration that drops or rewrites columns or tables. Where it is `disposable`, data may be dropped or recreated. The declaration covers shared and deployed databases; local development databases may be reset unless the project says otherwise.
- Use appropriate PostgreSQL types, including `timestamptz` for instants in time.
- Parameterize all SQL; never concatenate untrusted input into queries.
- Add indexes only for demonstrated or expected hot queries, and verify the benefit with a query plan when practical.
- Examine query plans for observed slow queries or changes to known performance-critical queries.
