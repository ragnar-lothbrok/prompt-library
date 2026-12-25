---
title: Get test cases from a requirement
description: Finds the cases the requirement forgot
tags: testing, planning
---

## When to use

Before writing tests for a feature.

## Prompt

```text
Write test cases for this requirement.

{{requirement}}

Make a table: case, input, expected result, why it matters.
Cover the normal path, limits, empty and very large input, wrong type,
wrong permission, two people at once, and failure of anything it
depends on.

Then list the questions the requirement does not answer. Don't invent
the answers.
```

## Notes

The list of questions is often worth more than the table.
