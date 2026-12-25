---
title: Take a first look at a dataset
description: Checks what the data can and cannot answer
tags: data, analysis
---

## When to use

Before any analysis of a new dataset.

## Prompt

```text
Help me understand this dataset before I analyse it.

COLUMNS AND SAMPLE: {{sample}}
MY QUESTION: {{question}}

1. What does one row stand for?
2. Which columns are likely to mislead, and why?
3. Which checks should I run first? Give the code in {{language}}.
4. Can this data answer my question? If only partly, say which part.

Don't report patterns from the sample as findings.
```

## Notes

"What is one row?" prevents most double counting.
