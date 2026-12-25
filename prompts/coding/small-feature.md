---
title: Build a small feature
description: Adds a feature in the style of the existing code with no extras
tags: coding, implementation
---

## When to use

A clear, contained feature in a codebase that already has conventions.

## Prompt

```text
Add this feature: {{feature}}

It is done when: {{done_when}}

- Find the closest existing feature and follow its structure.
- Change only what the feature needs. No refactoring on the side.
- Add no new dependency without asking.
- Add tests in the style already used here, and run them.
- Finish with what you changed, what you tested and what you did not.
```

## Notes

A concrete "done when" matters more than a long description.
