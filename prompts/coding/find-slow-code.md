---
title: Find what makes code slow
description: Measures first, then changes one thing at a time
tags: coding, performance
---

## When to use

Something feels slow and nobody knows why.

## Prompt

```text
Find out why {{operation}} is slow. It takes {{current_time}} and
should take {{target_time}}.

1. Measure where the time goes. Use a profiler or timers, not reading.
2. Show the top three costs with numbers.
3. Change the biggest one only, then measure again in the same way.
4. Keep the change only if the number moved.

Report before and after, how many runs, and on what data.
```

## Notes

Use data of production size. Small samples hide the slow part.
