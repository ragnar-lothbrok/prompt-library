---
title: Move code to another language
description: Ports behaviour and flags where the languages differ
tags: coding, migration
---

## When to use

Porting a function or module.

## Prompt

```text
Port this from {{from_language}} to {{to_language}}.

{{code}}

Write it the way an experienced {{to_language}} developer would, not
line by line. Keep the same results.

List every place the languages differ in a way that matters here:
integer size, rounding, text encoding, sort order, dates, null
handling, errors, concurrency. Give test inputs that would expose each.
```

## Notes

Run the same inputs through both versions and compare.
