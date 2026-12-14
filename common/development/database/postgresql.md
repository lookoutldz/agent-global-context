# PostgreSQL

- Manage schema changes through version-controlled migrations.
- Apply the compatibility policy resolved by the development entry to schema changes. Plan deployment order when needed.
- Never edit a migration that has been applied to a shared or deployed database; fix it with a new forward migration instead of requiring down scripts. A migration that failed and was rolled back was never applied and may be corrected in place.
- Apply the `Existing data` policy to drops and rewrites in shared or deployed databases. With `preserve`, migrate data forward and state the impact before running migrations that drop or rewrite columns or tables. Local development databases may be reset unless the project says otherwise.
- Use appropriate PostgreSQL types, including `timestamptz` for instants in time.
- Parameterize all SQL; never concatenate untrusted input into queries.
- Add indexes only for demonstrated or expected hot queries, and verify the benefit with a query plan when practical.
- Examine query plans for observed slow queries or changes to known performance-critical queries.
