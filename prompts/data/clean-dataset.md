---
title: Plan a data clean-up
description: Lists problems and rules before changing any value
tags: data, cleaning
---

## When to use

A messy table you did not make.

## Prompt

```text
Look at this data and plan how to clean it. Don't change it yet.

SAMPLE: {{sample}}
WHAT I NEED IT FOR: {{purpose}}

List each problem: column, example, how many rows in the sample, and
the rule you suggest. Mark which rules lose information.
Treat blank, zero and "unknown" as different until I confirm.
Then write a script in {{language}} that applies only the rules I
approve and prints the rows changed by each.
```

## Notes

Always keep the untouched original.
