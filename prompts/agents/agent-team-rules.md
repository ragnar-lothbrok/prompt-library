---
title: Rules for each agent in a team
description: Lines to add to every agent when facts are split between them
tags: agents, multi-agent
---

## When to use

Add to the system prompt of every agent in a team. First check that one agent really cannot do the job alone.

## Prompt

```text
The facts are split. Others can't see what you see.
Pass on facts and where you found them, not your guess.
If you have nothing new, say nothing.
```

## Notes

Let one agent, or a plain rule, make the final decision. Compare the team with a single agent on about 30 questions with known answers and the same total budget.
