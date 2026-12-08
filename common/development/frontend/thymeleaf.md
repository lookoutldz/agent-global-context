# Thymeleaf

- Keep templates focused on presentation; keep business logic in application code.
- Use `th:*` attributes for dynamic values and URLs; do not concatenate untrusted values into HTML, JavaScript, or URLs.
- Reuse existing fragments and layouts when they make a page clearer; do not extract fragments for one-off markup.
- Preserve form field names and validation error bindings expected by the controller.
- Add JavaScript only for client-side interaction that cannot be handled by normal links or form submissions.
