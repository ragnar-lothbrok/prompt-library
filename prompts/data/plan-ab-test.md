---
title: Plan an A/B test
description: Fixes the question and stopping rule before the start
tags: data, experiments
---

## When to use

Before a test goes live.

## Prompt

```text
Plan an A/B test.

CHANGE: {{change}}
WHY WE EXPECT IT TO HELP: {{reason}}
CURRENT RATE AND WEEKLY VISITORS: {{baseline}}

Give me: hypothesis, one main metric, two metrics that must not get
worse, who is included, the smallest effect worth finding, the inputs
for a sample size calculator, how long it will run, and what we do if
it wins, loses or shows nothing.

Name anything that could spoil it. Don't predict the result.
```

## Notes

Work out the sample size in a proper calculator, not in chat.
