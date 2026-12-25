---
title: Write unit tests that can fail
description: Tests behaviour, not the shape of the code
tags: testing, coding
---

## When to use

Code with few or no tests.

## Prompt

```text
Write unit tests for this code using {{framework}}.

{{code}}

- Test what callers rely on, not private details.
- One reason to fail per test, and a name that says what broke.
- Use fakes only for network, time and disk.
- Include limits and error cases.
- Work out expected values by hand, not by running the code.

Then, for each test, name a bug that would make it fail.
```

## Notes

Break the code on purpose once. If nothing fails, the tests are decoration.
