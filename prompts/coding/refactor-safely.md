---
title: Refactor without changing behaviour
description: Small, tested steps with behaviour held fixed
tags: coding, refactoring
---

## When to use

Code that works but is hard to change.

## Prompt

```text
Refactor {{target}} so that {{goal}}.

Behaviour must stay the same, including errors and edge cases.

1. Check which behaviour the tests cover. Add tests for what they miss.
2. Work in small steps and run the tests after each one.
3. Don't rename public functions or change data formats.
4. If you find a bug, report it separately. Don't fix it here.

At the end, tell me what is simpler now. If nothing is, undo it.
```

## Notes

State a goal such as "adding a payment type touches one file", not "cleaner".
