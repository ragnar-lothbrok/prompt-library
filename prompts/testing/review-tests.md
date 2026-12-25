---
title: Review a test suite
description: Finds tests that pass whatever the code does
tags: testing, review
---

## When to use

A green suite that still lets bugs out.

## Prompt

```text
Review these tests against the code they cover.

TESTS: {{tests}}
CODE: {{code}}

Find:
- Tests that would still pass if the code were wrong
- Tests that only check that a fake was called
- Important behaviour with no test
- Tests that depend on order, time or each other

For the three worst gaps, write the missing test.
```

## Notes

Useful after an incident: ask which test should have caught it.
