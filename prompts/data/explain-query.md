---
title: Explain a SQL query
description: Says what a query really returns, including its traps
tags: data, sql
---

## When to use

A query you inherited.

## Prompt

```text
Explain this query to someone who knows basic SQL.

{{query}}

- The question it answers, in one sentence
- What one row of the result stands for
- Each step in the order it takes effect
- Rows it leaves out without saying so
- Where nulls, duplicates or time zones could mislead

Then say what question people might wrongly think it answers.
```

## Notes

Compare the one-sentence answer with the report's title. They often differ.
