---
title: Explain an unfamiliar codebase
description: A guided tour of a repository that starts from what the code does
tags: coding, onboarding
---

## When to use

First day on a repository, before you change anything.

## Prompt

```text
Read this repository and explain it to an engineer who joins today.

1. What the product does, in three sentences.
2. The main folders and what each is responsible for.
3. One real request followed from entry point to response, naming
   the file and function at each step.
4. How to run it and how to run the tests.
5. Three things that would surprise a newcomer.

Open the files before you describe them. Mark anything you inferred
from names alone as "guess". My focus is: {{focus}}
```

## Notes

Follow the traced request yourself. If that part is right, the rest usually is.
