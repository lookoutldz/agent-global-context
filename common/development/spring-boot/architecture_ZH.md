# Spring Boot 架构

- 遵循仓库既有的目录布局；新项目或没有明确约定时，默认使用下述按技术职责分层的包结构；应用存在多个边界清晰的业务域时，使用按业务域组织的包结构。
- 使用传统的 Controller-Service-Repository/DAO 架构：Controller 负责请求校验、调用 Service 和映射响应；Service 承载应用和业务逻辑；Repository 或 DAO 处理持久化访问。
- 将非简单业务行为放在控制器和仓储之外，但不要为了分层而增加不能简化功能的层。
- 将事务边界放在执行数据变更的应用操作附近，通常位于服务层。
- 不要在协程、虚拟线程、线程池或并发任务之间传播、共享或依赖线程绑定的事务。每个事务应在单一执行上下文中同步完成，或显式定义相互独立的事务边界。
- 必需依赖使用构造器注入。
- 随着应用增长，避免循环依赖并保持清晰的依赖方向。
- 对外部可配置的行为使用配置属性；会造成启动或运行不安全的值必须校验。

## 默认包结构

- `$MAIN_SRC` 为主源码目录（通常为 `src/main/kotlin` 或 `src/main/java`），`$PACKAGE_PATH` 为应用根包路径，`$MAIN_RESOURCES` 通常为 `src/main/resources`。
- 将 `@SpringBootApplication` 启动类直接放在根包下，不要放入 `bootstrap`，以便默认组件扫描覆盖所有应用子包。
- 仅按需创建目录；这套结构不要求引入额外依赖或启用未使用的功能。

| 路径 | 职责 |
| --- | --- |
| `$MAIN_SRC/$PACKAGE_PATH/bootstrap` | 启动初始化逻辑，如 `ApplicationRunner`；初始化必须能适应应用重复启动。 |
| `$MAIN_SRC/$PACKAGE_PATH/component` | 职责明确的辅助 Spring 组件；业务逻辑放在 Service 中，避免成为杂物目录。 |
| `$MAIN_SRC/$PACKAGE_PATH/config` | Spring 配置类和 `@ConfigurationProperties` 属性类。 |
| `$MAIN_SRC/$PACKAGE_PATH/controller` | HTTP 请求校验、调用 Service 和响应映射。 |
| `$MAIN_SRC/$PACKAGE_PATH/dto` | 专用请求和响应 DTO。 |
| `$MAIN_SRC/$PACKAGE_PATH/entity` | 持久化实体。 |
| `$MAIN_SRC/$PACKAGE_PATH/enumeration` | 枚举类型。 |
| `$MAIN_SRC/$PACKAGE_PATH/exception` | 业务异常和统一异常处理。 |
| `$MAIN_SRC/$PACKAGE_PATH/repository` | Repository 或 DAO 持久化访问。 |
| `$MAIN_SRC/$PACKAGE_PATH/service` | 业务服务，以及有需要时定义的服务接口。 |
| `$MAIN_SRC/$PACKAGE_PATH/service/impl` | 确有接口抽象需求时的服务实现类；不强制每个 Service 都有接口和 `Impl`。 |
| `$MAIN_SRC/$PACKAGE_PATH/util` | 无状态的工具函数，通常不依赖 Spring 容器。 |
| `$MAIN_RESOURCES/static` | 按需存放静态 Web 资源。 |
| `$MAIN_RESOURCES/templates` | 按需存放服务端渲染模板。 |
| `$MAIN_RESOURCES/db/migration` | 使用 Flyway 默认路径时的数据库迁移脚本；使用其他迁移工具时遵循所选工具的约定。 |
| `$MAIN_RESOURCES/META-INF` | 有明确用途的框架或库元数据；普通应用不必创建。 |

- 单一实现且没有抽象需求的服务可以直接使用 `service/UserService` 等具体类；仅在接口确有价值时引入 `service/impl/UserServiceImpl`。
- 某一层规模增大时，可按需在该层内部增加业务子包，同时保留默认的顶层分层结构。

## 按业务域组织的包结构

- 将业务代码置于 `music`、`user` 等业务域根包下；每个业务域在内部维护自身的分层包结构。
- 项目的业务代码应在默认分层结构和按业务域结构中二选一，不要随意混用两种组织方式。
- 将 `bootstrap`、`component`、`config`、`exception` 和 `util` 等应用级横切代码统一放在 `common` 包下；不要为了与默认结构一致而创建空的业务域目录。

```text
$MAIN_SRC/$PACKAGE_PATH
├── common
│   ├── bootstrap
│   ├── component
│   ├── config
│   ├── exception
│   └── util
├── music
│   ├── controller
│   ├── dto
│   ├── entity
│   ├── enumeration
│   ├── repository
│   └── service
│       └── impl
└── user
    ├── controller
    ├── dto
    ├── entity
    ├── repository
    └── service
```

- 某个业务域的 Controller、DTO、Entity、Repository 和 Service 都应保留在该业务域下。需要跨域协作时，通过职责明确的 Service 能力交互，不要直接访问其他业务域的 Repository 或 Entity。
- 每个业务域内采用与默认结构相同的分层职责。
- 只创建业务域实际需要的包。示例中的 `user` 就没有枚举和 Service 接口。
