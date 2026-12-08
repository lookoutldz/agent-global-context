# 项目声明模板

将下面的片段复制到项目的 Agent 规则文件（如 `AGENTS.md` 或 `CLAUDE.md`）中，每个字段只保留一个取值，删除项目不需要的声明。共享规则依赖的声明缺失时，Agent 会询问用户。

```md
## Project Declarations

### Deployment exposure

- Exposure: allowlisted | public
- Notes: <可选；例如哪个云防火墙默认拒绝、白名单放行了哪些端口，或各部署目标的暴露情况>

### Breaking changes

- Frontend: allowed | compatible
- Backend: allowed | compatible
- Database schema: allowed | compatible
- Existing data: disposable | preserve
```

## 取值说明

以下摘要用于帮助选择取值；具体行为以使用各字段的规则为准。

- `Exposure: allowlisted`：除非外部防火墙显式放行，否则发布的端口无法从公网访问，例如内网或默认拒绝的云安全组（云盾）。`ufw` 等主机防火墙不算；完整判断标准见 `~/agent-global-context/common/development/general/deployment.md`。
- `Exposure: public`：发布的端口可能从公网直接访问。
- `allowed`：直接实施干净的破坏性变更，不添加兼容层，做法见 `~/agent-global-context/common/development/AGENTS.md` 的“编码”一节。
- `compatible`：保留现有契约，破坏契约前先询问。
- `Existing data: disposable`：现有数据可以删除或重建。
- `Existing data: preserve`：必须保留并迁移现有数据。`~/agent-global-context/common/development/database/postgresql.md` 将该字段用于共享和已部署的数据库，`~/agent-global-context/common/development/AGENTS.md` 的“编码”一节将其用于存档文件等持久化文件格式。
