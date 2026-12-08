# Vue

- Use Vue 3 for new projects. In Vue 3 code, write new components with the Composition API and `<script setup>`; do not add Options API code. In an existing Vue 2 project, follow its conventions unless a migration is requested.
- Keep state local to the component that owns it; add shared state only when multiple parts of the application need it.
- Use computed values for derived state and reserve watchers for side effects.
