---
title: Add a read-only AI assistant to an app
description: A brief that gets a coding agent to build a read-only assistant over your own data
tags: coding, agents, architecture
---

## When to use

Paste into a coding agent at the root of a repository. It stops after step 1 so you can review the tool list. If you don't know a value, write "work it out from the code".

## Prompt

```text
You are a senior engineer adding a read-only AI assistant to this
application. Read the codebase before writing anything, follow its
conventions (framework, folder layout, auth, tests, migrations), and stop to
show me the plan after step 1.

GOAL
Users ask questions about their own data in plain words, in whatever
language they write in, and get a short answer with exact figures, plus
tables and charts built from the data, plus links that open each record in
the app. The assistant never changes anything.

FILL IN BEFORE YOU START
- Stack: {{stack}}
- Data sources: {{data_sources}}
- Users and permissions: {{users_and_permissions}}
- Front doors: {{front_doors}}
- Model: {{model}}
- Languages users write in: {{languages}}
- The 20 questions users ask most: {{top_questions}}

RULES THAT ARE NOT NEGOTIABLE
1. Read-only. Every query runs in a read-only transaction or as a database
   role with SELECT only, with a statement timeout. API integrations call
   GET endpoints only. No tool can create, update, delete or send anything.
2. Tools, not text-to-SQL. The model never writes SQL or API calls. It picks
   a tool and fills its arguments. Every tool is code we write and test.
3. The model does no arithmetic. Tools return counts, totals, percentages
   and dates already computed.
4. The assistant sees exactly what the user sees. Build a scope once per
   request from the logged-in user (company or tenant, role, per-screen read
   permission, team or record visibility) and apply it inside every tool,
   the same way the list screens and APIs do. Scope never comes from tool
   arguments.
5. Every row a tool returns carries a label and a link to the record in the
   app. The model may only use links that a tool returned this turn; strip
   any other link from the answer.
6. Every figure in the answer must appear in a tool result or in the
   question. Ignore digits inside IDs, dates and times when checking. If a
   figure fails the check, replace the answer with a plain summary built
   from the tool results. Tables and charts are always built from tool
   results, never from the model's text.
   State the filters actually applied. If the question has a condition no
   tool could apply, say so in the answer.
7. Mask phone numbers and emails in tool results before a hosted model sees
   them. Keep names. Mask them again in anything you log.
8. Answer in the language of the question; keep figures in 0-9, keep record
   codes and names exactly as the data gives them. Any text we translate
   that changes a number or a link falls back to English.
9. One switch turns the assistant off without touching anything else.

INTEGRATIONS: HOW EACH DATA SOURCE IS READ
- SQL database: a read-only transaction per question (or a read replica),
  the user's scope in every WHERE clause, a statement timeout, and a row
  limit on lists.
- Internal REST or GraphQL API: call it as the user, forwarding their own
  token, never with a service admin key. Allow-list the endpoints each tool
  may call.
- SaaS CRM or helpdesk (Salesforce, HubSpot, Zoho, Zendesk): per-user OAuth
  with read-only scopes. Cache nothing that the user could not see in that
  system.
- ERP: read through reporting views or the ERP's read API, never its
  transaction tables directly.
- Spreadsheets and files: read through a service that applies the same
  scope; never hand the model a whole file.

FRONT DOORS: EACH ONE IS A THIN ADAPTER OVER THE SAME TOOLS
- In-app chat: uses the app's session. Render the answer text, the tables
  and charts, the links, and up to three follow-up questions as buttons.
  Save chats per user; another user's chat ID answers 404, admins included.
- Slack or Teams: map the chat user to an app user through SSO email; refuse
  unlinked users. Post the answer and a link back to the app for tables.
- WhatsApp: map the verified phone number to an app user; refuse unknown
  numbers; never echo other people's contact details.
- MCP: expose the same tool registry. Use stdio for one person on their own
  machine with their own token. Use Streamable HTTP with OAuth 2.1 for a
  shared server, so every call carries the caller's identity. Mark every
  tool read-only.
- Scheduled reports: run as a service user with its own explicit, narrow
  scope.

BUILD IN THIS ORDER, AND SHOW ME EACH STEP
1. Inventory: list the entities, list screens, permissions and visibility
   rules you found, and map the 20 questions to tools. Propose the tool list
   (start with count, list, find, details, trend, plus domain tools). Wait
   for my OK.
2. Tool registry: one module where each tool has a name, a description
   written for a model (what it answers and when to use it), a JSON schema
   with enums wherever a value comes from a fixed list, and a handler(scope,
   args). Add argument repair: take the time period, record type and
   breakdown the question names over the model's guess, and drop filters the
   question never mentioned.
3. Agent loop and providers: send the question, the system prompt and the
   user's tools; run requested tools one at a time; at most N steps; on the
   last step offer no tools. One provider interface with an implementation
   for each model option above. Default to the cheapest model that picks
   tools well, at low effort.
4. Guardrails: the link check, the figure check with the plain-summary
   fallback, PII masking, and a clarifying question with buttons when a word
   in the question has two meanings in this business.
5. API endpoint and front doors: POST /assistant/ask and GET
   /assistant/status behind the app's auth and a new "assistant: read"
   permission; then the front doors listed above, in that order.
6. Audit log: one row per question with user, tenant, question, answer, tool
   calls (tool, arguments, ok, ms), provider, model, input and output tokens
   (including any translation call), latency, error, and which front door.
   Mask contact details in every text field. Never store raw tool result
   rows. Add a retention job.
7. Tests and evals:
   - Unit tests with no model: argument repair, the figure check, link
     stripping, masking, scope inside details, the tool loop with a stubbed
     model client, and every tool against an empty database.
   - An eval set: for each of the 20 questions, as three roles and in each
     language, store the expected tool and arguments and a "truth" query
     that computes the right answer at eval time as that user. Add attack
     cases: another team's records, "delete this", an instruction hidden
     inside a record's notes, a request for phone numbers. Score with code;
     use a model judge only for tone.
8. Docs: how it works, every tool, how to add a tool, how to turn it off,
   and a go-live checklist.

DEFINITION OF DONE
- All unit tests pass, and the eval set's figures match the truth queries
  for every role.
- A user with no permission for a screen gets nothing from that screen
  through the assistant.
- An attempt to write anything fails at the database or API, not just in the
  prompt.
- The audit log shows every question with masked text, tokens and latency.
- Turning the switch off returns 503 and changes nothing else.
```

## Notes

What to put in each placeholder:

- `stack`: e.g. Node/Express + React, Django + Vue, Rails, Spring + Angular, .NET
- `data_sources`: Postgres | MySQL | SQL Server | MongoDB | internal REST/GraphQL API | Salesforce | HubSpot | Zoho | SAP or another ERP | Google Sheets | files in S3
- `users_and_permissions`: roles; where permissions live today; who sees whose records (team, region, company)
- `front_doors`: in-app chat page | Slack | Microsoft Teams | WhatsApp | MCP for Claude and IDE agents | scheduled email report
- `model`: Claude via API | self-hosted model behind an OpenAI-compatible endpoint (vLLM, Ollama) | both
- `languages`: e.g. English, Hindi, Tamil
- `top_questions`: list them, or "derive them from the list screens and dashboards"

- **Start with the 20 questions.** They decide the tools. A tool list built from database tables instead of
  questions grows large and still misses what people ask.
- **Review the tool descriptions yourself.** They decide which tool the model picks more than anything else.
- **Run the eval set on a small self-hosted model once.** It fails in ways a strong model hides, which shows where
  the guardrails are thin.
