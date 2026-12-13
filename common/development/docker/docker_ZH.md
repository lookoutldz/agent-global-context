# Docker 与 Docker Compose

本规则适用于 `Dockerfile`、`.dockerignore` 以及 Docker Compose 文件（`compose.yaml`、`docker-compose.yml`）。涉及服务器端口暴露、绑定地址和服务凭据时，同时遵循 `~/agent-global-context/common/development/general/deployment.md`。

## Dockerfile

- 基础镜像使用明确的主版本或次版本标签（如 `node:22-alpine`、`eclipse-temurin:21-jre`），要求严格可复现时固定 digest（`@sha256:...`），避免使用 `latest` 等浮动标签。
- 添加 `.dockerignore` 文件，将 `.git`、`.env`、本地依赖目录和构建产物排除出构建上下文。
- 编译或打包类应用使用多阶段构建，避免把编译器和中间缓存留在最终运行镜像中。
- 按变更频率从低到高排列指令（系统包、依赖清单在前，业务源码在后）以复用构建缓存；安装系统包时在同一 `RUN` 步骤内清理包管理器缓存。
- 严禁将密钥、令牌或 `.env` 文件打包进镜像层（`ARG`、`ENV`、`COPY`）。构建确需访问私有依赖凭据时，使用 BuildKit 密钥或 SSH 挂载（`RUN --mount=type=secret` 或 `RUN --mount=type=ssh`）。

## Docker Compose

- 新建 Compose 文件统一命名为 `compose.yaml`，不写已废弃的顶层 `version:` 字段；已有项目沿用原有文件名，除非正在迁移。
- 第三方服务镜像使用明确版本标签（要求严格可复现时固定 digest），不使用 `latest`。
- 服务器部署时沿用主机或项目的目录约定。两者均无约定时，推荐 `/srv/<stack>/`。若 `hosts.yaml` 未声明部署根目录，按 `~/agent-global-context/common/machine/AGENTS.md` 的要求，在变更主机前向用户确认目录。旧部署保留原路径，仅在维护需要时迁移。
- 每个新建的 Compose 栈使用独立目录，包含 `compose.yaml`、`.env`、`README.md` 以及目录映射所需的子目录（如 `./data`、`./config`）。
- 有状态数据必须显式持久化到容器可写层之外。沿用主机或项目已有的存储约定。新部署没有约定时，根据 UID/GID 权限、镜像初始化行为、备份与查看需求及宿主机系统，自主选择**目录映射**（如 `./data`）或 **Docker 命名卷**，并简述理由。迁移已有数据或方案之间存在明显取舍时，先说明利弊，向用户确认推荐方案后再执行。
- 真实密钥与环境差异配置放在已被 Git 忽略的 `.env` 文件中，不要硬编码在 `compose.yaml`；若 Compose 文件纳入 Git 管理，提供带占位符的 `.env.example`。
- 长期运行的服务器服务必须显式配置 `restart` 策略（如 `unless-stopped`）。日志轮转独立处理：宿主机 Docker daemon 已配置日志限额时沿用其策略，否则在 Compose 中配置（例如 `json-file` 配合 `max-size` 和 `max-file`）。
- 当其他服务通过 `depends_on` 搭配 `condition: service_healthy` 等待就绪，或需要明确检查容器健康状态时，配置 `healthcheck`。
