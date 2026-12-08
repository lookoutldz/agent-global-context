# Spring Data JPA

- Start with simple mappings and inspect generated queries when loading related data or when performance becomes relevant.
- Add optimistic locking or another concurrency strategy when concurrent updates could overwrite important data.
- In deployed environments, manage the schema with migrations and set `spring.jpa.hibernate.ddl-auto` to `validate` or `none`.
