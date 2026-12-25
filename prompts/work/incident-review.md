---
title: Write an incident review
description: Looks at causes in the system, not at who to blame
tags: work, operations, learning
---

## When to use

After an outage or a serious mistake.

## Prompt

```text
Write a review of this incident.

TIMELINE AND NOTES: {{timeline}}
IMPACT: {{impact}}

Sections: what happened, who was affected and for how long, timeline,
why it happened, why we didn't notice sooner, what helped, actions.
Use roles, not names. Ask why several times and stop at things we can
change. "Be more careful" is not an action.
Each action needs an owner and a date, or [OWNER?].
Mark gaps in the timeline.
```

## Notes

A few actions that get done beat a long list.
