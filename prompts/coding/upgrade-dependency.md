---
title: Upgrade a dependency
description: Finds the breaking changes that touch your code
tags: coding, maintenance
---

## When to use

A major version bump.

## Prompt

```text
Plan the upgrade of {{package}} from {{from_version}} to {{to_version}}.

1. Read the official release notes for every version in between. Give
   me the links.
2. Search our code for each breaking change. List only those that
   affect us, with file and line.
3. Note changed defaults, which break things quietly.
4. Give the order of work and what to test by hand.

If you can't open the release notes, say so. Don't fill in from memory.
```

## Notes

Upgrade alone in one commit so it can be undone cleanly.
