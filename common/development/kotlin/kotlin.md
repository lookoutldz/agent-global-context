# Kotlin

- Use the Kotlin and JVM versions configured by the project.
- Model absence with nullable types and handle nullability explicitly.
- Prefer Kotlin null-safety operators: use `?.` for nullable traversal, `?:` for defaults or early returns, and `as?` for fallible casts.
- Keep null-handling close to the nullable value. Prefer expressions and early returns over nested null checks; use scope functions only when they improve clarity.
- Do not introduce `Optional` in Kotlin business code; reserve it for explicit Java interoperability boundaries.
- Prefer immutable `val` properties and data classes for simple value objects.
- Prefer one top-level class per `.kt` file. Do not use a Kotlin file as the primary unit for grouping multiple unrelated classes.
- Avoid `!!` unless an invariant makes failure impossible and is documented nearby.
- Keep Java interoperability explicit when exposing Kotlin APIs to Java callers.
