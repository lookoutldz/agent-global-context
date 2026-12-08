# Java

- Use the Java version configured by the project.
- Prefer immutable state.
- Use `Optional` for return values when absence is expected; do not use it for fields or parameters.
- Process `Optional` declaratively with `map`, `flatMap`, `filter`, `orElseGet`, `orElseThrow`, or `ifPresentOrElse`; do not call `get()` or pair `isPresent()` with `get()`.
- Keep nullable references at API boundaries explicit, and validate required inputs early.
- Close I/O resources with try-with-resources.
- Preserve thread safety and document concurrency assumptions where they are not obvious.
