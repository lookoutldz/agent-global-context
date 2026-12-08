# 大体积文件

在本机或远程主机上下载或存放大体积文件的通用实践，如模型、数据集和大型包缓存（如 PyTorch、CUDA 的 wheel 包），不论是否使用 GPU。网络传输同时遵循 `~/agent-global-context/common/development/general/task-execution.md`。

- 不同工具存放模型和缓存的位置各不相同，因此在任务中决定存放位置，不使用固定目录。先找出工具当前使用的位置：它的环境变量（如 `HF_HOME`、`TORCH_HOME`、`OLLAMA_MODELS`）、它自己的配置，以及它已经下载过的文件。沿用该位置，已有的文件直接复用，不要重复下载。
- 下载前检查该位置所在磁盘的剩余空间。
- 只有在该位置位于系统盘、且主机的 `notes` 写明了更合适的数据盘，或磁盘空间不足以完成本次传输时，才在下载前询问用户，询问时给出建议位置。
- 项目自己的环境（如 `.venv`）留在项目内。
- 需要更改工具的存放位置时，优先通过只为任务自身命令设置的环境变量或参数实现。持久设置这些变量会修改环境变量或 shell 启动配置，主机规则列出了 `modifying_environment_variables` 或 `modifying_shell_profile` 时须先确认。
