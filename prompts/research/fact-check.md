---
title: Check the facts in a draft
description: Lists every claim and tries to verify each one
tags: research, writing, review
---

## When to use

Before you publish.

## Prompt

```text
Fact-check this draft.

{{draft}}

List every claim that could be wrong: numbers, dates, names, quotes,
"first" and "only". For each, search for the original source and mark:
CONFIRMED (link and date), WRONG (what is right, link), or
NOT FOUND (what you tried).

A news story repeating a claim is not confirmation. Never mark
something confirmed from memory. Put WRONG items first.
```

## Notes

Needs a model with web search. Open the links before trusting them.
