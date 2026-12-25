---
title: Describe a tool for a model
description: Helps a model pick the right tool and fill it in
tags: agents, tools
---

## When to use

Adding a tool to an agent.

## Prompt

```text
Write a description of this tool for a language model.

WHAT IT DOES: {{function}}
PARAMETERS: {{parameters}}
OTHER TOOLS IT COULD BE CONFUSED WITH: {{similar_tools}}

Say what question it answers, when to use it, when to use another one,
and what it returns, including when nothing is found.
For each parameter: meaning, format, an example, allowed values.
Say if it changes anything. Then give five user requests that should
call it and three that should not.
```

## Notes

Turn those eight requests into a test.
