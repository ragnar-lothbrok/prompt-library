---
title: Simplify a piece of code
description: Removes needless layers and says why each can go
tags: coding, refactoring
---

## When to use

Code with more structure than the job needs.

## Prompt

```text
Simplify this code without changing what it does.

{{code}}

Look for: layers with one caller, options nobody uses, checks for cases
that can't happen, repeated logic, and code the standard library covers.

For each removal, say why it is safe. Keep validation at the edges
where outside data comes in. If it is already simple, leave it alone.
```

## Notes

Check for callers outside the pasted code before accepting a removal.
