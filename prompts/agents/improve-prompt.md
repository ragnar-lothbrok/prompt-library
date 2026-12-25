---
title: Improve a prompt
description: Fixes a prompt from its failures, not from taste
tags: agents, prompting
---

## When to use

A prompt that works most of the time.

## Prompt

```text
Improve this prompt.

PROMPT: {{prompt}}
OUTPUTS THAT WERE WRONG, AND WHY: {{failures}}

1. For each failure, was it a missing fact, an unclear instruction, two
   rules in conflict, or something a prompt can't fix?
2. Change as little as possible. Prefer removing to adding.
3. Show the new prompt and link each change to a failure.
4. Name what the change might make worse.

Don't add general advice such as "be accurate".
```

## Notes

Run the old and new versions on the same cases, including ones that worked.
