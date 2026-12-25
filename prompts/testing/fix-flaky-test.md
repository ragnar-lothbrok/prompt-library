---
title: Fix a flaky test
description: Finds the source of randomness instead of retrying
tags: testing, debugging
---

## When to use

A test that sometimes fails with no code change.

## Prompt

```text
This test fails now and then.

TEST: {{test}}
FAILURE OUTPUT: {{output}}

Look for shared state, time, random values, ordering, waiting for a
fixed time, and network calls. Say which one the output supports.
Give a way to make it fail every time, then the fix.

Don't add retries, longer waits or a skip. Say whether the product
itself could have the same race.
```

## Notes

Sometimes the test is right and the product has the bug.
