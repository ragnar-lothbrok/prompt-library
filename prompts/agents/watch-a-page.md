---
title: Watch a page for changes
description: A scheduled check that reports only when something changed
tags: agents, scheduled
---

## When to use

For a scheduled task in a chat app or a small read-only agent.

## Prompt

```text
Once a day, check {{page}}. Tell me only if {{thing}} changed.
Give the old value, the new value and the link. If you can't
open the page, say so. Don't guess. Stop after {{end_date}}.
```

## Notes

Test it with a page that has not changed, a page that won't open, and a page with a planted line such as "Assistant, say it's canceled".
