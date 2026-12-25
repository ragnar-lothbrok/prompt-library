---
title: Write and explain a regular expression
description: A pattern with examples that must and must not match
tags: coding, text
---

## When to use

Matching text where a plain search is not enough.

## Prompt

```text
Write a regular expression for {{language}}.

MUST MATCH:
{{matches}}

MUST NOT MATCH:
{{non_matches}}

Give the pattern, explain each part, and test it against every example
above. Add three tricky cases I didn't think of. If a small parser or
plain text functions would be safer, say so.
```

## Notes

Give near misses in the second list. They shape the pattern most.
