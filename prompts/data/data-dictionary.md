---
title: Write a data dictionary
description: Documents each column and marks what is unknown
tags: data, documentation
---

## When to use

A table other people will use.

## Prompt

```text
Write a data dictionary for this table.

STRUCTURE: {{schema}}
SAMPLE ROWS: {{sample}}

For each column: meaning, type, unit, allowed values, can it be empty,
and an example. Say what one row stands for and how the table joins to
others. Mark every meaning you worked out from the name alone as
"confirm". End with the five questions to ask the table's owner.
```

## Notes

Use invented sample rows if the real ones hold private data.
