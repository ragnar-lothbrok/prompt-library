# Prompt library

Prompts I reuse, one file each, with notes on when to use them.

<!-- index:start -->
| Prompt | What it does | Tags |
|---|---|---|
| [Rules for each agent in a team](prompts/agents/agent-team-rules.md) | Lines to add to every agent when facts are split between them | agents, multi-agent |
| [Watch a page for changes](prompts/agents/watch-a-page.md) | A scheduled check that reports only when something changed | agents, scheduled |
| [Add a read-only AI assistant to an app](prompts/coding/add-read-only-assistant.md) | A brief that gets a coding agent to build a read-only assistant over your own data | coding, agents, architecture |
| [Extract structured fields from a document](prompts/data/extract-structured-fields.md) | Strict JSON extraction with a confidence for each field and no invented values | extraction, json |
| [Context sheet for a repeated job](prompts/research/context-sheet.md) | Gives a chat or project the fixed facts, current state and examples it needs | context, general |
| [Research brief](prompts/research/research-brief.md) | Makes a web-research answer show its searches, sample and gaps | research, web-search |
<!-- index:end -->

## Use a prompt

Open the file and copy the block, or use the script (Python 3, nothing to install):

```bash
python3 prompts.py list agents
python3 prompts.py get research-brief question="How many cafes in Pune open before 7am?" | pbcopy
```

`get` prints the prompt and tells you which placeholders are still empty.

## Add a prompt

1. Copy `TEMPLATE.md` to `prompts/<folder>/<name>.md` and fill it in. File names must be unique.
2. Run `python3 prompts.py index` to update the table above.
3. Run `python3 prompts.py check`, then commit.

Keep out passwords, keys, customer names and private work material. This repo is public.

## Licence

[MIT](LICENSE). Use the prompts anywhere; keep the copyright notice.
