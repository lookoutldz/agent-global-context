# React

- Keep state local to the component that owns it; add shared state only when multiple parts of the application need it.
- Split components when doing so makes a feature easier to understand or reuse; do not create abstractions for one use.
- Use effects for synchronizing with external systems, not for derived values that can be calculated during rendering.
