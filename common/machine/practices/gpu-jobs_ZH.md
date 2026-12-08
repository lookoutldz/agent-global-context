# GPU 任务

在本机或远程主机上运行 GPU 任务的通用实践，如训练、推理、渲染或视频编码。主机的用途说明、目录、注意事项与规则从 `~/agent-global-context/personal/machine/hosts.yaml` 中该主机的条目读取。时长估算、任务目录与日志、过程监控和付费资源同时遵循 `~/agent-global-context/common/development/general/task-execution.md`。任务需要下载或存放模型、数据集等大体积文件时，同时遵循 `~/agent-global-context/common/machine/practices/large-files.md`。

- 启动 GPU 任务前先运行 `nvidia-smi`，检查任务将使用的显卡，例如 `CUDA_VISIBLE_DEVICES` 选中的显卡。若其中任一张卡上已有本任务以外的进程占用超过 1 GB 显存或超过 10% 的利用率，除非用户明确要求，否则不要启动。显卡同时驱动显示器时，不把显示服务器或桌面合成器（如 `Xorg`、`gnome-shell`、`dwm.exe`）算作占用进程，而是从可用显存中扣除其占用。
- 用于估算时长的基准测试须在目标显卡上运行，不要沿用其他显卡的估算，尤其是带宽或半精度吞吐受限的非标显卡（如矿卡）。
- 机器学习任务中，模型放不下可用显存时，减小 batch size、使用混合精度或进行量化。仅为提速时，先在目标显卡上测出混合精度确有加速再启用。
