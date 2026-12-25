---
title: Check code for security holes
description: Looks for reachable weaknesses and skips theory
tags: coding, security, review
---

## When to use

Your own code, before it meets the public.

## Prompt

```text
Check this code, which I own, for security problems.

{{code}}

WHO CAN REACH IT: {{exposure}}

Follow outside input to where it is used. Look at: missing permission
checks, access to other users' records, injection, unsafe file paths,
requests to addresses the user controls, secrets in code or logs.

For each problem: the line, who could abuse it, what they would gain,
and the fix. Separate "reachable now" from "worth hardening".
```

## Notes

This does not replace a proper review for payment, login or health data.
