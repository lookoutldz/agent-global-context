# Vue

- 新项目使用 Vue 3。在 Vue 3 代码中，新组件使用 Composition API 和 `<script setup>`；不要新增 Options API 代码。现有 Vue 2 项目遵循其既有约定，除非明确要求迁移。
- 将状态保留在拥有它的组件内；仅在应用的多个部分都需要时再添加共享状态。
- 对派生状态使用计算属性，并将 watcher 保留给副作用。
