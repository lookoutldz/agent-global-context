# 开发上下文

本规则说明通用的软件开发实践。英文规则文件为执行时的权威来源；中文对照文件仅用于说明。

若直接从本文件进入，先读取 `~/agent-global-context/common/general/AGENTS.md` 和可选的 `~/agent-global-context/personal/general/AGENTS.md`，按需加载操作规则。

## 规则优先级

任务同时涉及操作机器时，`~/agent-global-context/common/machine/AGENTS.md` 和 `~/agent-global-context/personal/machine/hosts.yaml` 中目标主机的规则与本规则一并适用。两者不一致时，遵循更严格的一方。

若 `~/agent-global-context/personal/development/AGENTS.md` 存在，其中的个人规则优先于本目录中冲突的规则，除非需求明确说明。

## 项目声明

部分规则依赖只有用户才知道的信息。从项目自身的 Agent 规则文件（如 `AGENTS.md` 或 `CLAUDE.md`）中的 `Project Declarations` 一节读取这些信息。模板见 `~/agent-global-context/common/development/templates/project-declarations.md`。

- `Deployment exposure` 供 `general/deployment.md` 使用。
- `Breaking changes` 供下文“编码”一节、`api/http-api.md` 和 `database/postgresql.md` 使用。

当前需求中的明确指令在该需求范围内优先于声明。某项变更依赖的声明在项目中缺失时：

- 进行该变更前先询问用户。每个字段都算一项独立声明，因此即使所在小节存在，缺少的字段也要询问。每个会话对每项缺失声明只问一次，并在会话剩余部分沿用该回答。
- 建议用户把回答写入项目规则文件，并提供对应的模板片段。只有在用户同意后才写入文件。
- 无法询问用户时，不进行依赖缺失声明的变更；完成其余工作，并说明暂缓了哪些内容。

## 通用

根据软件开发工作涉及的内容遵循以下规则。

### 编码

- 遵循仓库现有的结构、命名、格式化和依赖管理约定。
- 新增项目尚未使用的包仓库或 registry（如构建脚本中的 Maven 仓库、`.npmrc` 中的 registry）前，先询问用户。
- 变更应聚焦于所要求的行为；不要重构无关代码。
- 按项目对所改领域的 `Breaking changes` 声明执行（见上文“项目声明”一节）。声明为 `allowed` 时，优先采用干净的破坏性变更：同步更新已知调用方，并移除因本次变更而过时的代码或垫片，不要添加兼容层。声明为 `compatible` 时，保留现有契约，破坏契约前先询问。
- 没有对应字段的契约，按最接近的字段处理：库 API、CLI 选项和配置格式按 `Backend` 执行，客户端代码按 `Frontend` 执行；持久化文件格式（如存档文件）按 `Existing data` 执行。有仓库外使用者的契约（如已发布的库或公开 API），除非需求另有说明，按 `compatible` 处理。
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

任务涉及以下任一领域时，读取对应文件：

| 领域 | 读取时机 | 文件 |
| --- | --- | --- |
| 部署 | 修改服务器的部署配置（如 Docker、Docker Compose、CI 部署或基础设施配置）时 | `~/agent-global-context/common/development/general/deployment.md` |
| Docker 与 Compose | 编写或修改 `Dockerfile`、`.dockerignore` 或 Docker Compose 文件时 | `~/agent-global-context/common/development/docker/docker.md` |
| Java | 修改 Java 项目时 | `~/agent-global-context/common/development/java/java.md` |
| Kotlin | 修改 Kotlin 项目时 | `~/agent-global-context/common/development/kotlin/kotlin.md` |
| Spring Boot 核心 | 修改 Spring Boot 项目时 | `~/agent-global-context/common/development/spring-boot/architecture.md` |
| HTTP API | 实现或修改 HTTP API 时（若控制器仅负责渲染页面，则改用相应的模板规则） | `~/agent-global-context/common/development/api/http-api.md` |
| Spring Data JPA | 变更代码使用 Spring Data JPA 时 | `~/agent-global-context/common/development/spring-boot/jpa.md` |
| PostgreSQL | 变更代码或迁移使用 PostgreSQL 时 | `~/agent-global-context/common/development/database/postgresql.md` |
| Gradle | 项目使用 Gradle，或变更影响构建时 | `~/agent-global-context/common/development/gradle/gradle.md` |
| Node.js 包管理器 | 处理任何使用 Node.js 包管理的项目时，例如前端、Node.js 后端或 CLI 工具（与框架专属规则一并适用） | `~/agent-global-context/common/development/nodejs/package-manager.md` |
| Thymeleaf | 修改服务端渲染的 Thymeleaf 模板时 | `~/agent-global-context/common/development/frontend/thymeleaf.md` |
| 静态 Web | 修改未使用前端框架的 HTML、CSS 或浏览器端 JavaScript 时 | `~/agent-global-context/common/development/frontend/static-web.md` |
| React | 修改 React 应用时 | `~/agent-global-context/common/development/frontend/react.md` |
| Vue | 修改 Vue 应用时 | `~/agent-global-context/common/development/frontend/vue.md` |
| Godot | 修改 Godot 项目时 | `~/agent-global-context/common/development/godot/godot.md` |
