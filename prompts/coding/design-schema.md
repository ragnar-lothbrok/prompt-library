---
title: Design a database schema
description: Tables derived from questions the app must answer
tags: coding, database, design
---

## When to use

A new feature that needs to store data.

## Prompt

```text
Design tables for: {{feature}}

DATABASE: {{database}}
QUESTIONS IT MUST ANSWER: {{queries}}
EXPECTED ROWS IN A YEAR: {{volume}}

Give me the create statements with keys, constraints and nullability.
Then, for each question, the query and the index it uses.
Say which rules the database enforces and which are left to the app.
Point out any column that repeats data and why that is worth it.
```

## Notes

Leaving out the real questions is the usual reason a schema gets redone.
