---
title: Plan a change before coding
description: Gets a short plan with files, risks and a stop before any edit
tags: coding, planning
---

## When to use

Any change that touches more than one or two files.

## Prompt

```text
Plan this change. Do not edit any files yet.

CHANGE: {{change}}

Read the relevant code first, then give me:
- The files you will change and why, one line each
- Existing code you will reuse instead of writing new code
- What could break, and how we would notice
- The smallest version worth shipping
- Questions only I can answer (none is a fine answer)

Then stop and wait for my OK.
```

## Notes

If the plan lists files you did not expect, ask about those first.
