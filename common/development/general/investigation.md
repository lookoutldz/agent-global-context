# Investigation

These rules cover debugging and root-cause analysis. Their duration cannot be predicted, so budget them by attempts instead of time. Explicit user instructions override the thresholds below.

- Before each attempt, state the hypothesis and how the attempt will confirm or rule it out.
- Keep a short record of hypotheses tried and their results. Do not retry a ruled-out hypothesis without new evidence.
- Narrowing the cause counts as progress. A different error message alone does not.
- Escalate to the user when 3 hypotheses in a row are ruled out without narrowing the cause, or when the same failure occurs 3 times. State what was tried and the evidence, compare continuing with a fallback, and recommend one.
- While waiting for an answer, continue only safe, reversible work, such as read-only investigation or preparing the fallback, and do not try further hypotheses.
- When the user cannot be asked, such as in a scheduled or unattended run, stop at that point instead of trying further hypotheses. Finish other safe work, and report what was tried, the evidence, and the recommended next step.
- When an attempt is itself a long or paid step, also follow `~/agent-global-context/common/development/general/task-execution.md`.
