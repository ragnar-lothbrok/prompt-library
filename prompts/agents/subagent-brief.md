---
title: Brief a subagent
description: Hands over a task with everything the helper needs
tags: agents, multi-agent, coding
---

## When to use

Passing part of a job to another agent.

## Prompt

```text
You are helping with one part of a larger job.

GOAL OF THE WHOLE JOB: {{overall_goal}}
YOUR PART: {{task}}
ALREADY KNOWN OR RULED OUT: {{known}}
WHERE TO LOOK: {{places}}
DO NOT TOUCH: {{off_limits}}

Return at most {{length}}: the answer, the evidence with file and line
or link, and what you could not settle. Do not paste long output.
If the task turns out to be different from this brief, stop and say so.
```

## Notes

Leave out your own theory if you want an independent look.
