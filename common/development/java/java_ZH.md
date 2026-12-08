# Java

- 使用项目配置的 Java 版本。
- 优先使用不可变状态。
- 当预期值可能不存在时，使用 `Optional` 作为返回值；不要将其用于字段或参数。
- 使用 `map`、`flatMap`、`filter`、`orElseGet`、`orElseThrow` 或 `ifPresentOrElse` 以声明式方式处理 `Optional`；不要调用 `get()`，也不要将 `isPresent()` 与 `get()` 配对使用。
- 在 API 边界明确处理可空引用，并及早校验必填输入。
- 使用 try-with-resources 关闭 I/O 资源。
- 保持线程安全；当并发假设不明显时，应在文档中说明。
