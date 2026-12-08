# Godot

- Target the Godot version declared by `project.godot`; do not introduce APIs from a different major version.
- Keep scenes focused on a single responsibility. Prefer composing reusable scenes and scripts over building large, deeply nested scene trees.
- Attach behavior to the node that owns it. Use node groups, signals, or explicit references for communication instead of broad scene-tree searches in gameplay loops.
- Use typed GDScript for new public variables, function parameters, and return values when the type is known.
- Define player-facing actions in the Input Map and check named actions (for example, `Input.is_action_pressed("move_left")`) instead of hard-coded keys.
- Keep resource and scene references valid after moves or renames. Prefer editor-managed references such as exported `Resource`, `PackedScene`, or node-path fields where appropriate.
- Connect signals deliberately and keep handlers small. Disconnect or guard runtime connections when a node can be freed before the sender.
- Do not edit `.godot/` generated files. Commit source scenes, scripts, assets, and project configuration; follow the project's existing import and version-control conventions.
- Run the affected scene or project after behavior changes. Check the debugger for script errors and verify relevant input, UI, and game-state transitions.
