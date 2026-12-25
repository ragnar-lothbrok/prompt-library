---
title: Find the root cause of a bug
description: Separates evidence from theory before any fix is written
tags: coding, debugging
---

## When to use

A bug you can describe but not explain.

## Prompt

```text
Find the cause of this bug. Do not fix it yet.

WHAT HAPPENS: {{actual}}
WHAT SHOULD HAPPEN: {{expected}}
STEPS OR ERROR: {{evidence}}

1. Reproduce it, or say exactly why you can't.
2. List up to four possible causes. For each, name one check that
   would rule it out.
3. Run the checks and report the results.
4. Name the cause, with the file and line that prove it.

If the evidence does not settle it, say so and tell me what to log.
```

## Notes

Ask for the fix only after the cause is proven.
