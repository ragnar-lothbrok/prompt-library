---
title: Build a test set for an assistant
description: Questions that reflect real use and known weak spots
tags: agents, evaluation, testing
---

## When to use

Before changing a prompt or a model.

## Prompt

```text
Help me build a test set for an assistant that {{job}}.

REAL QUESTIONS: {{real_questions}}
KNOWN FAILURES: {{failures}}

Propose 30 cases: about half everyday, a quarter hard or unclear, the
rest things it can't answer or should refuse.
For each: the message, what a good answer must contain, what it must
not contain, and whether code or a person should mark it.
Don't make up the correct facts. Write [FILL IN] where I must.
```

## Notes

Keep a few cases aside that you never tune against.
