---
title: Speed up a slow SQL query
description: Works from the query plan instead of guessing at indexes
tags: coding, database, performance
---

## When to use

A query you have already measured as slow.

## Prompt

```text
This query is slow. Work from the plan, not from habit.

QUERY:
{{query}}

PLAN (with actual times and rows):
{{plan}}

INDEXES AND TABLE SIZES: {{indexes}}

1. Which step takes the time, and why?
2. Where are estimated and actual rows far apart?
3. Suggest up to three changes, best first, with the cost of each
   (slower writes, more disk).
4. For any rewrite, explain why it returns exactly the same rows,
   including nulls and duplicates.
```

## Notes

Compare old and new results on real data before shipping a rewrite.
