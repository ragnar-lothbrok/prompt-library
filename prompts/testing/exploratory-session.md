---
title: Plan an exploratory test session
description: A one-hour hunt aimed at likely weak spots
tags: testing, planning
---

## When to use

Something new that has passed its scripted tests.

## Prompt

```text
Plan a 60-minute exploratory test of {{feature}}.

WHAT CHANGED: {{changes}}
WHO USES IT: {{users}}

Give me five missions, riskiest first. For each: what to try, odd data
to use, what a problem would look like, and minutes to spend.
Include one mission as an impatient user and one on a poor connection.
End with a short sheet for my notes.
```

## Notes

Write down what you did not get to. That is part of the result.
