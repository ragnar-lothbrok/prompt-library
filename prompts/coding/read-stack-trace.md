---
title: Read a stack trace
description: Turns an error into a likely cause and a next check
tags: coding, debugging
---

## When to use

An error message you don't recognise.

## Prompt

```text
Explain this error.

ERROR AND STACK TRACE:
{{trace}}

WHAT I WAS DOING: {{context}}

Tell me:
- What the message means in plain words
- The first line in the trace that is our code, not a library
- The most likely cause and how sure you are
- One command or log line that would confirm it

Don't suggest a fix until the cause is confirmed.
```

## Notes

Remove tokens, addresses and customer data from the trace before pasting.
