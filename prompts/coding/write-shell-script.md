---
title: Write a safe shell script
description: A script that checks first and can be run twice
tags: coding, scripting
---

## When to use

Automating a chore on your machine or server.

## Prompt

```text
Write a shell script that: {{task}}

SYSTEM: {{system}}

- Stop on the first error and on unset variables.
- Quote every variable. Handle file names with spaces.
- Have a dry-run option that prints what it would do.
- Check that needed tools exist before starting.
- Running it twice must not do damage.
- Never delete anything outside {{allowed_folder}}.

Explain any line a beginner would not understand.
```

## Notes

Do the dry run first, on a copy.
