---
title: Write SQL from a question
description: States its assumptions and guards against double counting
tags: data, sql
---

## When to use

A business question and tables you can describe.

## Prompt

```text
Write a {{database}} query for this question.

QUESTION: {{question}}
TABLES: {{schema}}

Before the query, state how you read the question: which dates, which
records are left out, what counts as one.
Use only columns I listed. Watch for joins that multiply rows.
After it, give a second, simpler query I can use to check the total.
```

## Notes

Run it on a period where you already know the answer.
