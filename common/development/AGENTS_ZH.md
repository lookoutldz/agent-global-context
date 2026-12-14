# 开发上下文

## 项目声明

部分规则依赖只有用户才知道的信息。从项目自身的 Agent 规则文件（如 `AGENTS.md` 或 `CLAUDE.md`）中的 `Project Declarations` 一节读取这些信息。模板见 `~/agent-global-context/common/development/templates/project-declarations.md`。

`Deployment exposure` 决定服务器部署默认值。`Breaking changes` 决定下文的兼容性和数据保留策略。

当前请求的明确指令优先于项目声明。只读审查无需补填声明。变更所需的字段缺失时，按以下规则处理。

- 变更前询问用户。每个会话对每项缺失字段只问一次，在本次会话中沿用回答。
- 建议用户把回答写入项目规则文件，并提供对应的模板片段。只有在用户同意后才写入文件。
- 无法询问用户时，不进行依赖缺失声明的变更；完成其余工作，并说明暂缓了哪些内容。

### 兼容性与数据保留

当前请求未明确指定策略时，按以下顺序逐项判断契约。各技术栈规则使用判定结果。

1. 有仓库外使用者的契约（如已发布的库或公开 API）按 `compatible` 处理，即使项目允许破坏性变更。
2. 其余契约按对应字段判断。HTTP API 使用 `Backend`，客户端使用 `Frontend`，数据库结构使用 `Database schema`。库 API、CLI 选项和配置格式按所属的客户端或后端判断。需要的字段缺失时按上文处理。

- `allowed` 时优先直接变更契约，同步更新已知调用方，移除过时的代码和兼容层。
- `compatible` 要求保留现有契约。确需破坏契约时先询问用户。
- 单独按 `Existing data` 判断数据库中的现有数据和存档等持久化文件。`preserve` 要求迁移并保留数据，`disposable` 允许删除或重建。允许改变结构不代表允许丢弃数据。

## 通用

根据软件开发工作涉及的内容遵循以下规则。

### 编码

- 遵循仓库现有的结构、命名、格式化和依赖管理约定。
- 新增项目尚未使用的包仓库或 registry（如构建脚本中的 Maven 仓库、`.npmrc` 中的 registry）前，先询问用户。
- 变更应聚焦于所要求的行为；不要重构无关代码。
- 优先编写清晰、职责单一的小型代码单元，并在系统边界显式处理错误。
- 对用户可见的异步数据和操作处理加载、空数据和失败状态。
- 验证不受信任的输入，避免在代码、日志或错误信息中暴露敏感数据。

### 文档

- 当公开行为、配置或契约发生变化时，新增或更新文档。
- 新建文档前，先查找相关内容，优先更新已有文档，避免重复。
- 项目文档默认集中存放在仓库根目录的 `docs/` 下。项目已有其他明确的文档目录约定时，沿用该约定。按需创建目录，未被要求时不迁移已有文档。
- `README.md` 和 `AGENTS.md` 保留在各自适用的目录中。遵循工具、框架或平台对文件路径的要求。作为项目源文件的 Markdown 文件不受文档目录约定限制。

### 测试

- 为已变更的可观察行为新增或更新自动化测试。
- 保持测试具有确定性、隔离性和可读性。
- 覆盖成功路径以及相关的失败或边界场景。
- 提交变更前，在本地运行范围最小的相关测试套件。
- 说明已运行的相关检查。若测试确实不可行，说明原因、人工验证方式和仍然存在的风险。

## 按需规则

按本步设计、审查、实现、构建、测试或调试的对象读取所有匹配项。只读审查也适用。项目使用某技术本身不触发该项。执行命令前再检查涉及的构建工具和包管理器。

| 领域 | 适用对象 | 文件 |
| --- | --- | --- |
| 部署 | 服务器部署配置，包括 CI 和基础设施 | `~/agent-global-context/common/development/general/deployment.md` |
| Docker 与 Compose | `Dockerfile`、`.dockerignore` 或 Compose 配置 | `~/agent-global-context/common/development/docker/docker.md` |
| Java | Java 代码或语言约定 | `~/agent-global-context/common/development/java/java.md` |
| Kotlin | Kotlin 代码或语言约定 | `~/agent-global-context/common/development/kotlin/kotlin.md` |
| Spring Boot 核心 | Spring Boot 应用结构、组件、事务或配置 | `~/agent-global-context/common/development/spring-boot/architecture.md` |
| HTTP API | HTTP API 契约或处理逻辑。仅渲染页面时改用模板规则 | `~/agent-global-context/common/development/api/http-api.md` |
| Spring Data JPA | Spring Data JPA 映射、仓库或查询 | `~/agent-global-context/common/development/spring-boot/jpa.md` |
| PostgreSQL | PostgreSQL 模式、查询或迁移 | `~/agent-global-context/common/development/database/postgresql.md` |
| Gradle | Gradle 构建、依赖、配置或任务执行 | `~/agent-global-context/common/development/gradle/gradle.md` |
| Node.js 包管理器 | Node.js 包管理，包括创建项目、依赖、锁文件和运行项目脚本 | `~/agent-global-context/common/development/nodejs/package-manager.md` |
| Thymeleaf | 服务端渲染的 Thymeleaf 模板 | `~/agent-global-context/common/development/frontend/thymeleaf.md` |
| 静态 Web | 未使用前端框架的 HTML、CSS 或浏览器端 JavaScript | `~/agent-global-context/common/development/frontend/static-web.md` |
| React | React 组件、状态或应用行为 | `~/agent-global-context/common/development/frontend/react.md` |
| Vue | Vue 组件、状态或应用行为 | `~/agent-global-context/common/development/frontend/vue.md` |
| Godot | Godot 项目、场景、脚本或资源 | `~/agent-global-context/common/development/godot/godot.md` |
