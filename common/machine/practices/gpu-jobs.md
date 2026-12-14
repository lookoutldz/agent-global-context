# GPU Jobs

Before running a local or remote GPU workload such as training, inference, rendering or video encoding, read the host’s summary, directories, notes and rules in `~/agent-global-context/personal/machine/hosts.yaml`.

- Before starting a GPU job, run `nvidia-smi` and check the GPUs the job will use, such as those selected by `CUDA_VISIBLE_DEVICES`. Do not start if a process outside the job already uses more than 1 GB of VRAM or more than 10% utilization on one of them, unless the user explicitly says to. When the GPU also drives a display, do not count the display server or desktop compositor, such as `Xorg`, `gnome-shell`, or `dwm.exe`; subtract its VRAM from what is available instead.
- Run the benchmark for a duration estimate on the target card. Do not reuse estimates from other cards, especially for non-standard or compute-limited GPUs (such as mining cards with reduced PCIe bandwidth or half-precision throughput).
- For machine learning jobs, when a model does not fit in the available VRAM, reduce the batch size, use mixed precision, or quantize it. To gain speed alone, enable mixed precision only after a benchmark shows a speedup on the target card.
