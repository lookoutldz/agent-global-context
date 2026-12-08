# Gradle

- 对所有 Gradle 命令使用项目的 Gradle Wrapper。
- 使用范围和配置最精确的依赖声明方式。
- 按照仓库约定集中管理插件和依赖版本。
- 没有明确的构建时需求时，不要新增插件或依赖。新增仓库按 `~/agent-global-context/common/development/AGENTS.md`“编码”一节中的包仓库规则执行。
- 提交构建相关变更前，运行相关的 Gradle 验证任务。
