# Task Execution

These rules cover steps where the agent may go a long time without visible progress, such as builds, test suites, training, batch migrations, deployments, and large transfers, and steps that spend money. For debugging and root-cause analysis, follow `~/agent-global-context/common/development/general/investigation.md`. Explicit user instructions override the thresholds below.

- A long step is a step expected to take more than 10 minutes.
- A paid step is a step that consumes paid resources, such as rented GPUs, cloud instances, or metered APIs.

## Long Steps

### Before Starting

- Estimate the duration from earlier runs of the same work. When none exist, run a small benchmark on the target machine first.
- State the estimated range in one line.
- Decide how the step can resume after an interruption, such as checkpoints, idempotent steps, or skipping finished work, so that a failure does not force a restart from the beginning.
- Identify a fallback before starting a high-risk step.

### While Running

- Run long steps detached from the agent session when the tool allows it. Before relying on a detached job, confirm that it survives the session ending.
- Give each long job its own directory with its command, configuration, and log file. Redirect stdout and stderr to the log file instead of relying on terminal or SSH session output.
- Make sure a hung job is noticed, not only a finished one. If the tool reports only when a job exits, schedule one check at the upper estimate with the tool's own scheduling. For a paid step whose upper estimate is longer than 30 minutes, also check every 30 minutes, so a job that hangs early does not hold paid resources until the upper estimate. Do not poll at short intervals.
- Judge progress by evidence, such as log growth, new outputs or checkpoints, advancing counters, or CPU and GPU activity. Expecting to finish soon is not evidence.
- Measure elapsed time from real timestamps, such as the job's recorded start time; do not guess it.

### Overruns

- If a step passes its upper estimate and still shows progress, allow one buffer of at most the original estimate. State the progress so far, the cause of the overrun, and the new estimate.
- When a step finishes well outside its range, report the estimated and actual time so that later estimates improve.

## Network Transfers

Network transfers, such as downloading dependencies, models, datasets, or container images, have the least predictable duration. Detect a slow transfer early instead of waiting for the upper estimate.

- Before downloading or extracting more than 10 GB, check the free space on the target disk.
- Within the first minute of a transfer whose size is known, measure the actual rate and project the total duration from the remaining size.
- Treat the transfer as slow only when the projection exceeds both twice the estimate and 10 minutes. A short transfer that runs a few minutes long is not worth testing alternatives.
- Change package sources, mirrors, or proxies only as the package source rule under Safety in `~/agent-global-context/common/machine/AGENTS.md` allows.
- When a transfer is slow, measure the alternatives that the machine context declares: mirrors in the host's `trusted_sources`, and relay hosts in `hosts.yaml`, following `~/agent-global-context/common/machine/practices/relay-hosts.md`. Use short tests that write nothing, such as a ranged request to `/dev/null`.
- Present the results to the user and let the user choose the route. For each option, give the measured rate and the projected duration, plus the relay details that those practices require.
- While waiting for the choice, let the current transfer continue. When the user cannot be asked, keep the direct route and report the measurements.
- After a transfer through another source or relay, verify integrity with a published checksum, the expected size, or the package manager's own verification.

## Paid Resources

- Before a paid step, state the expected cost from the price and the time estimate. Get approval unless the request already approves this spend or a budget that covers it.
- Do not exceed the approved cost. Escalate before the spend would pass it.
- Save needed outputs and checkpoints, then stop or release paid resources once the work no longer needs them, unless the user asked to keep them.
- A stalled step or a wait for a human decision does not by itself end the need. Release the resources only when restarting would cost less than idling for the expected wait. Count reprovisioning time, data on instance-local disks, and the risk of not getting the resource back, such as on contested or preemptible GPU pools. State the choice and the idle cost per hour.
- Idle time on kept resources counts toward the approved cost. Escalate before idling would pass it.
- When a paid step ends, report the actual spend or billed time.

## Escalation

Escalate to the user when any of the following is true:

- A long step has used its buffer, or the remaining work will not fit in it.
- A step shows no new evidence of progress for as long as its upper estimate, or for 30 minutes on a paid step if that is shorter.
- The same failure occurs 3 times.
- The next spend would exceed the approved cost.

When escalating:

- State what is done, where the work is blocked, and the evidence.
- Compare continuing the current plan with the fallback: remaining time, cost, and confidence for each, plus what the fallback gives up and how much finished work it keeps.
- Recommend one option and explain why.
- While waiting for an answer, continue only safe, reversible work, such as read-only checks or preparing the fallback. Wait for approval before destructive or hard-to-reverse actions.
- Do not switch to a fallback that reduces the requested scope without approval.
- When the user cannot be asked, such as in a scheduled or unattended run, stop the escalated step at a resumable point, and release paid resources unless they would be hard to get back and the approved cost covers idling until the user is expected to answer. Finish other safe work, and report what was held and what was kept.
