---
title: Design an HTTP API
description: Endpoints, errors and limits worked out from real callers
tags: coding, api, design
---

## When to use

Before building an endpoint other people will call.

## Prompt

```text
Design an HTTP API for: {{purpose}}

WHO CALLS IT: {{callers}}

For each endpoint give the method, path, request, response and one
realistic example. Also decide:
- What happens when the same request arrives twice
- Error format, with the status code for each failure
- Paging and the largest page allowed
- Who may call it, and whose data they can see
- How a field can be added later without breaking callers

List the choices you were unsure about and what you picked.
```

## Notes

Write one real client call against the design before building it.
