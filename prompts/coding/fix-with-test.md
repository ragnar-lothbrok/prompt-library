---
title: Fix a bug with a failing test first
description: Proves the bug, fixes it, then proves the fix
tags: coding, debugging, testing
---

## When to use

Once you know what is wrong.

## Prompt

```text
Fix this bug: {{bug}}

1. Write a test that fails because of the bug. Run it and show me
   the failure.
2. Make the smallest change that fixes the cause, not the symptom.
3. Run that test and the rest of the suite.
4. Search for the same mistake elsewhere and list the places. Don't
   change them yet.

Never weaken or skip a test to make it pass.
```

## Notes

Read the failing output. A test that fails for another reason proves nothing.
