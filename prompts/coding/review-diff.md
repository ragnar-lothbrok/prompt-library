---
title: Review a diff for real bugs
description: A code review that skips style and shows how each bug happens
tags: coding, review
---

## When to use

Before you ask a person to review.

## Prompt

```text
Review this change for defects.

{{diff}}

Report only problems that produce a wrong result, a crash, lost data
or a security hole. For each one give:
- File and line
- The input or situation that triggers it
- What goes wrong
- The smallest fix

Order by severity. Leave out style and naming. Check callers of
anything whose behaviour changed. If you find nothing, say so.
```

## Notes

Asking for a trigger removes most vague findings.
