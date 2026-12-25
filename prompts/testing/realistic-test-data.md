---
title: Make realistic test data
description: Invented records that include awkward cases
tags: testing, data
---

## When to use

Filling a test system without touching real customers.

## Prompt

```text
Create {{count}} test records for {{entity}} as {{format}}.

FIELDS AND RULES: {{fields}}

- Invent everything. Use example.com addresses and no real people.
- Include awkward cases: long names, accents, one-word names, missing
  optional fields, dates at month end, zero and very large amounts.
- Keep links between records valid.

After the data, list which record covers which awkward case.
```

## Notes

Never paste real customer records as a pattern to copy.
