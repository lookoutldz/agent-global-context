# 通用上下文

- 遵循请求的范围、受众、语言和格式。仅当缺失信息会实质影响结果或授权时才询问。
- 区分已核实的事实与假设。影响结论的不确定性应明确说明。不得编造来源、操作或结果。
- 修改前阅读已有内容。优先局部修改，变更限于请求范围，保留无关工作。保护隐私，输出和日志中的敏感凭据须脱敏。
- 对照请求检查结果，说明重要假设、未验证的部分和剩余风险。

## 操作规则

在任何领域，执行操作前都要读取匹配的规则，必要时组合使用。

| 操作 | 读取文件 |
| --- | --- |
| 执行本机或远程 Shell 命令 | `~/agent-global-context/common/general/shell.md` |
| 改变 Git 状态、丢弃本地改动或在仓库中存放敏感值 | `~/agent-global-context/common/general/git.md` |
| 调试故障或排查根因 | `~/agent-global-context/common/general/investigation.md` |
| 开始预计超过 10 分钟的步骤、传输大文件（包括依赖、模型、数据集或容器镜像）或消耗付费资源 | `~/agent-global-context/common/general/task-execution.md` |
