---
title: Explain why a number moved
description: Checks for broken data before looking for causes
tags: data, analysis
---

## When to use

A metric jumped or dropped.

## Prompt

```text
{{metric}} went from {{before}} to {{after}} between {{period}}.

WHAT I KNOW: {{context}}

Give me an order of checks:
1. Is it real? Tracking, late data, changed definitions, holidays.
2. Is it unusual compared with normal ups and downs?
3. Which part moved? Suggest up to five ways to split it.
4. What happened just before?

For each check, say what I would see if it were the cause. Don't pick
a cause until I bring results.
```

## Notes

Broken tracking is worth ruling out first because it is cheap to check.
