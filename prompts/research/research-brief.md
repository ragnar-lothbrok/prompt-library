---
title: Research brief
description: Makes a web-research answer show its searches, sample and gaps
tags: research, web-search
---

## When to use

For any question where the AI searches the web, so it does not search for its own guess.

## Prompt

```text
MY QUESTION: {{question}}

RULES FOR THE SEARCH
1. First say who would collect this data. Look there first.
2. Never type your own guess into a search. No number that
   isn't in my question.
3. Don't search for "cheap", "expensive" or "over X" unless
   you also search for the opposite.
4. Decide what to count before you look, and tell me.
5. If the data isn't there, say so. Don't fill the gap.

GIVE ME BACK
- The answer, or "I couldn't find out"
- How many examples it rests on, and how you picked them
- What you left out, and why
- Every search you typed, in order
```

## Notes

Check the answer when it comes back:

```
WHEN THE ANSWER COMES BACK
[ ] Any search with a number I didn't give?   -> run it again
[ ] Any search that assumes the answer?       -> run it again
[ ] Fewer than 10 examples behind a "typical"? -> a rough idea
[ ] All examples from one site or directory?  -> a rough idea
[ ] Is there an official figure to compare?   -> check it
[ ] Would I act on this?  If yes, one person checks 3 examples
```
