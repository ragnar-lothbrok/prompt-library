---
title: Write a pull request description
description: Gives a reviewer the reason, the risk and how to test
tags: coding, git, review
---

## When to use

Opening a pull request.

## Prompt

```text
Write a pull request description from this diff and these notes.

DIFF: {{diff}}
NOTES: {{notes}}

Use these headings:
Summary: two sentences.
Why: the problem, from the user's side.
Changes: only the ones a reviewer should look at.
How to test: numbered steps with the expected result.
Risk: what could go wrong and how to undo it.

Say "not tested" where that is true.
```

## Notes

Follow the test steps once yourself before posting.
