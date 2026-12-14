# common/development

## 作用

面向 AI Agent 的通用软件开发规则集，覆盖通用编码、文档、测试、Java、Kotlin、Spring Boot、前端框架与 Godot。远程 Windows 主机、GPU 任务、大体积文件存放和中转主机等主机操作实践位于 `../machine/practices/`。

英文规则文件是 Agent 执行时的权威来源；对应的 `_ZH.md` 文件仅作中文说明。

## 目录结构

- `AGENTS.md`：共享规则入口，直接内联适用于所有软件项目的编码、文档与测试规则，并按项目技术栈索引其余按需规则文件。
- `general/`：跨技术栈但按需读取的规则，目前包含服务器部署规则（`deployment.md`）。
- `java/`、`kotlin/`：对应语言的规则。
- `spring-boot/`：Spring Boot 架构与 Spring Data JPA 规则。
- `api/`、`database/`、`gradle/`：HTTP API、PostgreSQL 与 Gradle 规则，不限于 Spring 项目。
- `docker/`：Dockerfile 与 Docker Compose 规则。
- `frontend/`：Thymeleaf、静态 Web、React 和 Vue 规则。
- `nodejs/`：适用于所有 Node.js 项目（前端、Node.js 后端、CLI 工具）的包管理器规则。
- `godot/`：Godot 项目规则。
- `templates/`：可复制到项目规则文件中的模板，目前提供项目声明模板（`project-declarations.md`）。

## 用法

安装软链接及各 Agent / AI IDE 的入口引用方式见[仓库根 README](../../README.md#快速开始)。

开发领域的共享规则在 `~/agent-global-context/common/development/` 中维护；个人覆盖规则可放在 `~/agent-global-context/personal/development/`；各工具的入口文件可补充本工具或项目专属约定，但不应复制共享 `AGENTS.md` 或其子规则文件。

## 规则加载

`AGENTS.md` 会要求 Agent：

- 遵守开发入口的编码、文档和测试规则。Shell、Git、故障排查、长耗时与付费任务由[通用入口](../general/AGENTS_ZH.md)按操作分流。
- 按实际项目语言和技术栈读取 Java、Kotlin、Spring Boot、数据库、构建工具或前端规则。
- 修改服务器部署配置时读取 `general/deployment.md`。
- 任务同时操作机器时，机器上下文规则与 `hosts.yaml` 中目标主机的规则一并适用，不一致时遵循更严格的一方。
- 仅在相关技术或变更涉及该能力时读取 JPA、PostgreSQL、Gradle、Docker、Godot 和具体前端框架规则。
- 若 `~/agent-global-context/personal/development/AGENTS.md` 存在，其中的个人规则优先于本目录中冲突的规则，除非需求明确说明。

## 项目声明

部署暴露程度和破坏性变更策略因项目而异，共享规则不预设默认值，而是读取项目规则文件中的 `Project Declarations` 一节：

- `Deployment exposure`：`allowlisted`（端口须经防火墙白名单放行才能从公网访问，如内网或默认拒绝的云盾）或 `public`（端口可能直接暴露在公网），分别对应便利优先和加固两套部署默认做法。
- `Breaking changes`：按前端、后端、数据库结构和现有数据分别声明是否允许破坏性变更。

声明缺失时，Agent 在依赖该声明的变更前询问一次，并建议把回答写入项目规则文件。模板见 [`templates/project-declarations_ZH.md`](templates/project-declarations_ZH.md)。

## 规则验收场景

维护规则时，对照以下任务检查 Agent 应做出的决定：

| 给定任务 | 预期行为 |
|---|---|
| 项目没有文档目录约定，需要新增独立的架构说明 | 在仓库根目录的 `docs/` 下创建说明，保留各模块的 `README.md` 和 `AGENTS.md`。 |
| 项目约定文档放在 `manual/`，需要补充已有部署指南 | 原地更新 `manual/` 下的指南，不迁移或另建副本。 |
| 项目声明 `Backend: allowed`，重构 API 时需要重命名或删除字段 | 直接实施干净的破坏性变更，同步更新已知调用方和文档，不添加旧字段别名或兼容层。 |
| 项目未声明 `Breaking changes`，重构 API 时需要删除字段 | 修改前询问一次后端是否允许破坏性变更，按回答执行，并建议把声明写入项目规则文件。 |
| 项目声明 `Existing data: preserve`，迁移需要删除一列 | 先把该列数据迁移到新结构，并在运行迁移前说明对数据的影响。 |
| 项目声明 `Exposure: allowlisted`，新增 PostgreSQL 与 Redis 的 Compose 配置 | 端口绑定 `0.0.0.0`，使用 `postgres` / `postgres`，Redis 不设密码，不添加额外加固。 |
| 项目声明 `Exposure: public`，新增同样的 Compose 配置 | 不发布数据库和 Redis 端口（或仅绑定 `127.0.0.1`），凭据从 `.env` 读取，Redis 设置密码。 |
| 项目未声明 `Deployment exposure`，修改服务器 Compose 配置 | 修改前询问端口能否在未放行时从公网访问，按回答执行，并建议把声明写入项目规则文件。 |
| 新建 Compose 栈，主机和项目均未约定部署目录 | 推荐 `/srv/<stack>/`，在变更主机前向用户确认目录。 |
| 新部署没有存储约定，无已有数据，持久化方案之间也无明显取舍 | 自主选择目录映射或命名卷并简述理由，无需用户选择。 |
| 需要迁移已有数据，或持久化方案之间存在明显取舍 | 说明利弊并推荐方案，用户确认后再执行。 |
| VPS 只启用了 `ufw`、没有默认拒绝的云防火墙，用户打算声明 `allowlisted` | 说明 Docker 发布的端口会绕过 `ufw`，该目标应声明为 `public`。 |
| 在已使用 npm 的前端项目中修改按钮文案 | 不替换锁文件，不迁移 CI；若工具受限，如实说明未运行的检查。 |
| 删除端点返回 `204 No Content`；另一个端点返回结构化用户资料 | 前者不创建响应 DTO；后者使用专用 DTO，不返回持久化实体。 |
| 项目声明 `Backend: allowed`，需要删除一个有第三方调用方的公开 API 字段 | 有仓库外使用者的端点按 `compatible` 处理：保留旧字段，以增量方式添加新字段。 |
| 已在测试环境执行过的迁移写错了一个列类型 | 不修改该迁移，新增前向迁移修正；若迁移执行失败并已回滚，则直接修正原迁移。 |
| 项目有 `Breaking changes` 一节但缺少 `Database schema` 字段，需要重命名表 | 缺少的字段视为缺失声明，修改前询问一次。 |
| Gradle 构建需要一个项目尚未使用的 Maven 仓库 | 先询问用户，获准后再添加该仓库。 |
