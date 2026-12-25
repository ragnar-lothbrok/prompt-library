---
title: Write a system prompt
description: A short, testable set of instructions for an assistant
tags: agents, prompting
---

## When to use

Starting a new assistant.

## Prompt

```text
Write a system prompt for an assistant.

ITS JOB: {{job}}
WHO USES IT: {{users}}
TOOLS AND WHAT EACH CAN CHANGE: {{tools}}
WHAT IT MUST NEVER DO: {{never}}

Say what to do in plain sentences, with the reason where it isn't
obvious. Cover what to do when it lacks information, when a request is
out of scope, and how long answers should be. No repeated rules.
Then give ten test messages, including three that should be refused,
and the result you expect for each.
Tell me which "never" rules must be enforced in code instead.
```

## Notes

A rule in a prompt is a request. Put real limits in the tools.
