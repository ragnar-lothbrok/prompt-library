---
title: Write a commit message
description: Says why the change was made, not just what changed
tags: coding, git
---

## When to use

When the diff is ready and the message is not.

## Prompt

```text
Write a commit message for this diff.

{{diff}}

WHY I MADE IT: {{reason}}

First line: under 65 characters, says what changes, no full stop.
Then a blank line and one to four short lines on why, and anything a
reader could not see from the diff. No list of files. Don't claim
tests or benefits I didn't mention.
```

## Notes

Two unrelated reasons usually mean two commits.
