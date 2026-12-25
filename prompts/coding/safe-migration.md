---
title: Write a safe database migration
description: A step-by-step migration that keeps the old code working
tags: coding, database
---

## When to use

Changing a table that is in use.

## Prompt

```text
Write a migration for: {{change}}

DATABASE AND VERSION: {{database}}
TABLE SIZE: {{rows}}

The old and new versions of the app will run at the same time.

- Split it into steps that are each safe to deploy alone.
- Say which locks each step takes and roughly what they block.
- Backfill in batches, and make it safe to run twice.
- Give the way back for each step, or say there isn't one.
- Give a query that proves each step worked.
```

## Notes

Try it on a copy with a realistic number of rows.
