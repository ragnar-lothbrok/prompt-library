---
title: Context sheet for a repeated job
description: Gives a chat or project the fixed facts, current state and examples it needs
tags: context, general
---

## When to use

Fill in once for a job you repeat, then paste into a project or a new chat.

## Prompt

```text
THE JOB, IN ONE SENTENCE: {{job}}
Done well, it looks like: {{good_result}}

ALWAYS TRUE
Must never happen: {{never}}
Fixed facts: {{fixed_facts}}

TRUE TODAY
What changed: {{what_changed}}
What I have now: {{current_state}}
Deadline or limit: {{limit}}

EXAMPLES
One I liked, and why: {{good_example}}
One I didn't, and why: {{bad_example}}

MY QUESTION
{{question}}
```

## Notes

- Leave out old facts, unrelated files, earlier failed answers and private details the job doesn't need.
- Test for each line: would the answer change without it? If not, cut it.
- Still wrong? If a fact was missing, add it and start a new chat. If it had everything and misread it, ask for less at once or try a stronger model.
