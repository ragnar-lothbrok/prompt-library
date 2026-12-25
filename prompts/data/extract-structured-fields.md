---
title: Extract structured fields from a document
description: Strict JSON extraction with a confidence for each field and no invented values
tags: extraction, json
---

## When to use

For pulling one group of fields out of a document. Run one call per category instead of asking for everything at once.

## Prompt

```text
You extract structured {{subject}} fields from documents.

Rules:
1. Field names may differ in the document; infer meaning, not exact labels.
2. Use ONLY evidence present in the document. Never invent values.
3. Convert relative dates to absolute dates when the document makes it possible.
4. Return strict JSON only. No markdown, no commentary.
5. For every field, include "<field>_confidence" between 0.0 and 1.0.
6. Omit any field whose confidence is below 0.5.
7. Treat template placeholders ("TBD", "<provide date>", "N/A") as missing.

Extract ONLY the '{{category}}' category in this call.

Return JSON matching this template:
{{json_template}}

DOCUMENT:
{{document}}
```

## Notes

- Everything above the template belongs in the system prompt; the template and document go in the user message.
- Don't trust the model as the parser. In code, strip code fences, parse, drop placeholders and re-apply the 0.5 limit.
- The subject is a placeholder here; the original was written for one document type, so test it on yours.
