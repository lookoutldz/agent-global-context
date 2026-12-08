# Agent 全局上下文

本文件是 `~/agent-global-context/` 下共享 Agent 规则的根入口。英文规则文件为执行时的权威来源；`_ZH.md` 文件为中文说明。

## 上下文分层

- `common/`：可复用的通用软件开发与机器操作规则。
- `personal/`：可选的个人覆盖规则与本机配置（在本仓库中通过 `.gitignore` 忽略）。

## 规则优先级

- 在同一领域内，`~/agent-global-context/personal/` 下的规则优先于 `~/agent-global-context/common/` 中冲突的规则，除非当前需求明确说明。机器上下文中的 `forbidden` 规则属于例外，即使请求明确要求也不能移除或覆盖。
- 任务同时涉及软件开发与操作机器时，开发规则与机器规则一并适用。两者不一致时，遵循更严格的一方。

## 开发上下文

处理任何软件项目时，请阅读：

- `~/agent-global-context/common/development/AGENTS.md`
- 若存在，一并阅读 `~/agent-global-context/personal/development/AGENTS.md`。

## 机器上下文

任务可能检查、配置或操作本机或远程主机时，请阅读：

- `~/agent-global-context/common/machine/AGENTS.md`
- 若存在，一并阅读 `~/agent-global-context/personal/machine/AGENTS.md`。
