# 静态 Web

- 在添加自定义 JavaScript 行为前，优先使用语义化 HTML 和原生控件。
- 将页面专属的 JavaScript 和 CSS 放在页面附近；仅在出现真实复用后再提取共享代码。
- 项目使用 Bootstrap 或 Tailwind CSS 时，遵循其既有约定，不要再引入另一套样式体系。
- 保持 DOM 更新明确，并在将不受信任的数据插入页面前进行转义。
