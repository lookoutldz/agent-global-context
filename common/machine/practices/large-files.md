# Large Files

These rules cover large files on local and remote hosts, including models, datasets and large package caches such as PyTorch or CUDA wheels.

- Different tools keep models and caches in different places, so decide the location during the task instead of using a fixed directory. First find where the tool already stores them: its environment variables, such as `HF_HOME`, `TORCH_HOME`, or `OLLAMA_MODELS`, its own configuration, and files it has already downloaded. Use that location, and reuse files that are already there instead of downloading them again.
- Check free space on the destination disk before downloading large files. Also check the output disk before extracting more than 10 GB.
- Ask the user before downloading only when the location is on the system drive and the host's `notes` name a better data drive, or when the disk lacks space for the transfer. Propose a location when asking.
- Keep a project's own environment, such as `.venv`, inside the project.
- To change a tool's location, prefer environment variables or options set for the task's own commands. Setting them persistently changes environment variables or the shell profile, so confirm it first when the host's rules list `modifying_environment_variables` or `modifying_shell_profile`.
