# Agent 全局上下文

英文规则为执行依据，`_ZH.md` 文件为中文说明。

## 规则分流

始终读取 `~/agent-global-context/common/general/AGENTS.md`，若存在，再读取 `~/agent-global-context/personal/general/AGENTS.md`。日常交流和概念解释通常只需这两份规则。

每一步开始前，按下表加载所有匹配的规则及对应的可选个人入口 `~/agent-global-context/personal/<domain>/AGENTS.md`。已读规则直接复用。根据交付目标和实际副作用判断，不能仅凭工作目录、文件扩展名或提及某项技术选择领域。

| 步骤涉及的工作 | 读取文件 |
| --- | --- |
| 查找、核实或比较外部证据 | `~/agent-global-context/common/research/AGENTS.md` |
| 面向读者撰写、编辑、翻译、摘要或整理内容 | `~/agent-global-context/common/writing/AGENTS.md` |
| 清洗、关联、分析数据集或制作可视化 | `~/agent-global-context/common/data/AGENTS.md` |
| 设计、审查、修改、构建、测试或调试软件，包括软件配置、技术契约和实现指南 | `~/agent-global-context/common/development/AGENTS.md` |
| 检查或操作本机或远程主机、提出机器变更、使用 GPU、处理大文件、为慢速传输选择线路或使用中转主机 | `~/agent-global-context/common/machine/AGENTS.md` |

临时编写计算脚本本身不触发开发规则。仅读写项目文件不触发机器规则。可能改变主机状态时，先加载机器规则，包括写入项目工作区和会话临时目录之外的位置。任何领域都按通用入口的要求加载操作规则。

## 规则优先级

- 同一领域内（包括通用层），个人规则优先于冲突的公共规则，除非当前请求明确另有说明。
- 同时遵循所有适用领域的规则。开发与机器要求冲突时，遵循更严格的一方。机器 `forbidden` 规则始终有效，即使用户明确要求也不能移除或覆盖。
