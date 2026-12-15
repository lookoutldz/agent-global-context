# Spring Boot Architecture

- Follow the project's documented package conventions. Where they leave gaps, follow the established layout of the module being changed. Do not reorganize existing packages solely to match the examples below.
- When no convention applies, use the layer-based layout by default. Use the domain-first layout when the application has multiple clear business domains.
- Use the traditional Controller-Service-Repository/DAO structure: controllers handle request validation, service calls, and response mapping; services contain application and business logic; repositories or DAOs handle persistence access.
- Keep non-trivial business behavior out of controllers and repositories, without adding layers that do not simplify the feature.
- Keep transaction boundaries close to the application operation that changes data, usually in the service layer.
- Do not propagate, share, or rely on a thread-bound transaction across coroutines, virtual threads, thread pools, or concurrent tasks. Complete each transaction synchronously within one execution context, or define independent transaction boundaries explicitly.
- Use constructor injection for required dependencies.
- Avoid circular dependencies and keep dependency direction clear as the application grows.
- Use configuration properties for externally configurable behavior; validate values that would make startup or runtime unsafe.

## Default Package Layout

- `$MAIN_SRC` is the main source directory (typically `src/main/kotlin` or `src/main/java`), `$PACKAGE_PATH` is the application's base package path, and `$MAIN_RESOURCES` is typically `src/main/resources`.
- Place the `@SpringBootApplication` class directly in the base package, not in `bootstrap`, so default component scanning covers all application subpackages.
- Create directories only when needed; this layout does not require adding dependencies or enabling unused features.

| Path | Responsibility |
| --- | --- |
| `$MAIN_SRC/$PACKAGE_PATH/bootstrap` | Startup initialization, such as `ApplicationRunner`; initialization must tolerate repeated application starts. |
| `$MAIN_SRC/$PACKAGE_PATH/component` | Supporting Spring beans with a single, well-defined responsibility. Keep business logic in services. |
| `$MAIN_SRC/$PACKAGE_PATH/config` | Spring configuration classes and `@ConfigurationProperties` types. |
| `$MAIN_SRC/$PACKAGE_PATH/controller` | HTTP request validation, service calls, and response mapping. |
| `$MAIN_SRC/$PACKAGE_PATH/dto` | Dedicated request and response DTOs. |
| `$MAIN_SRC/$PACKAGE_PATH/entity` | Persistence entities. |
| `$MAIN_SRC/$PACKAGE_PATH/enumeration` | Enum types. |
| `$MAIN_SRC/$PACKAGE_PATH/exception` | Business exceptions and centralized exception handling. |
| `$MAIN_SRC/$PACKAGE_PATH/repository` | Repository or DAO persistence access. |
| `$MAIN_SRC/$PACKAGE_PATH/service` | Business services and service interfaces when needed. |
| `$MAIN_SRC/$PACKAGE_PATH/service/impl` | Service interface implementations when an interface is justified; do not require an interface and `Impl` pair for every service. |
| `$MAIN_SRC/$PACKAGE_PATH/util` | Stateless utility functions, normally independent of the Spring container. Keep business rules out of this package. |
| `$MAIN_RESOURCES/static` | Static web assets, when needed. |
| `$MAIN_RESOURCES/templates` | Server-rendered templates, when needed. |
| `$MAIN_RESOURCES/db/migration` | Database migration scripts when using Flyway's default location; follow the chosen migration tool's conventions otherwise. |
| `$MAIN_RESOURCES/META-INF` | Framework or library metadata with a specific purpose; not required for ordinary applications. |

- A single-implementation service without an abstraction requirement may be a concrete class such as `service/UserService`; introduce `service/impl/UserServiceImpl` only when an interface is useful.
- When several classes in `component` or `util` share a distinct responsibility, group them in a dedicated package such as `client`, `listener`, or `converter`.
- As a layer grows, add business-specific subpackages within it when needed, while retaining the default top-level layers.

## Domain-First Package Layout

- Organize business code under a domain root such as `music` or `user`. Each domain owns its own layered packages.
- Choose either the default layer-based layout or this domain-first layout for business code in a project; do not mix the two organizational styles arbitrarily.
- Reserve `common` for application-wide concerns. Business domains may depend on `common`, but `common` must not depend on any business domain.
- Keep domain-specific configuration, exceptions, supporting components, and utilities in the owning domain. For example, place `SongNotFoundException` in `music/exception` and a domain-independent global exception handler in `common/exception`.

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

- Keep a domain's controllers, DTOs, entities, repositories, and services in that domain. Do not access another domain's repositories or entities directly; expose a focused service-level capability when cross-domain collaboration is needed.
- Within each domain, apply the same layer responsibilities as the default layout.
- Create only the packages a domain needs. In the example, `user` has no enumerations or service interfaces.

## Personal Overrides

If `~/agent-global-context/personal/development/spring-boot/architecture.md` exists, read it. Apply the relevant personal Spring Boot architecture rules in place of any conflicting rules in this document. All other rules in this document still apply.
