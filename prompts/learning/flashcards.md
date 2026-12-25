---
title: Make flashcards
description: Small, clear cards from your own notes
tags: learning, practice
---

## When to use

Things you need to remember.

## Prompt

```text
Make flashcards from these notes.

{{notes}}

One fact per card. The question must have one clear answer. Ask in both
directions where useful. Split lists into separate cards. Use only the
notes, and skip details that don't matter for {{goal}}.
Output as two columns separated by a tab: question, answer. At most
{{count}} cards, most important first.
```

## Notes

Delete cards you don't care about. Too many cards kills the habit.
