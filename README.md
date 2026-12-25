# Prompt library

Ready-to-copy prompts for coding, data, writing, work and learning. One file each, with a note on when to use it.

They are written for any chat assistant or coding agent. They have not been tested model by model, so try one on a case where you know the answer before you rely on it.

## Use a prompt

Open the file and copy the block, or use the script (Python 3, nothing to install):

```bash
python3 prompts.py list agents
python3 prompts.py get research-brief question="How many cafes in Pune open before 7am?" | pbcopy
```

`get` prints the prompt and tells you which placeholders are still empty.

## Add a prompt

1. Copy `TEMPLATE.md` to `prompts/<folder>/<name>.md` and fill it in. File names must be unique.
2. Run `python3 prompts.py index` to update the list below.
3. Run `python3 prompts.py check`, then commit.

Keep out passwords, keys, customer names and private work material. This repo is public.

## Prompts

<!-- index:start -->
**117 prompts:** [Agents](#agents) (12) · [Career](#career) (6) · [Coding](#coding) (23) · [Data](#data) (12) · [Learning](#learning) (8) · [Product](#product) (10) · [Research](#research) (11) · [Testing](#testing) (8) · [Work](#work) (14) · [Writing](#writing) (13)

### Agents

| Prompt | What it does |
|---|---|
| [Rules for each agent in a team](prompts/agents/agent-team-rules.md) | Lines to add to every agent when facts are split between them |
| [Answer only from documents](prompts/agents/answer-from-documents.md) | Grounded answers that quote their source or say no |
| [Set limits on an agent's actions](prompts/agents/ask-before-acting.md) | Tells an agent when to act, when to ask and when to stop |
| [Build a test set for an assistant](prompts/agents/build-test-set.md) | Questions that reflect real use and known weak spots |
| [Sort messages into categories](prompts/agents/classify-messages.md) | Consistent labels with an honest "not sure" |
| [Hand over a long session](prompts/agents/hand-over-session.md) | A note that lets a fresh chat carry on |
| [Improve a prompt](prompts/agents/improve-prompt.md) | Fixes a prompt from its failures, not from taste |
| [Judge answers with a rubric](prompts/agents/judge-answers.md) | A strict marker for comparing outputs |
| [Brief a subagent](prompts/agents/subagent-brief.md) | Hands over a task with everything the helper needs |
| [Describe a tool for a model](prompts/agents/tool-description.md) | Helps a model pick the right tool and fill it in |
| [Watch a page for changes](prompts/agents/watch-a-page.md) | A scheduled check that reports only when something changed |
| [Write a system prompt](prompts/agents/write-system-prompt.md) | A short, testable set of instructions for an assistant |

### Career

| Prompt | What it does |
|---|---|
| [Think through a career choice](prompts/career/career-decision.md) | Clears up what you want before comparing offers |
| [Write a cover letter](prompts/career/cover-letter.md) | A short letter about why you and why them |
| [Prepare interview stories](prompts/career/interview-stories.md) | Turns your experience into short, true stories |
| [Practise a job interview](prompts/career/mock-interview.md) | Realistic questions with honest feedback |
| [Write a self-review](prompts/career/self-review.md) | Evidence of your work without bragging or hiding |
| [Tailor a résumé to a job](prompts/career/tailor-resume.md) | Brings forward what is true and relevant |

### Coding

| Prompt | What it does |
|---|---|
| [Add a read-only AI assistant to an app](prompts/coding/add-read-only-assistant.md) | A brief that gets a coding agent to build a read-only assistant over your own data |
| [Design an HTTP API](prompts/coding/design-api.md) | Endpoints, errors and limits worked out from real callers |
| [Design a database schema](prompts/coding/design-schema.md) | Tables derived from questions the app must answer |
| [Explain an unfamiliar codebase](prompts/coding/explain-codebase.md) | A guided tour of a repository that starts from what the code does |
| [Find the root cause of a bug](prompts/coding/find-root-cause.md) | Separates evidence from theory before any fix is written |
| [Find what makes code slow](prompts/coding/find-slow-code.md) | Measures first, then changes one thing at a time |
| [Fix a bug with a failing test first](prompts/coding/fix-with-test.md) | Proves the bug, fixes it, then proves the fix |
| [Plan a change before coding](prompts/coding/plan-before-code.md) | Gets a short plan with files, risks and a stop before any edit |
| [Read a stack trace](prompts/coding/read-stack-trace.md) | Turns an error into a likely cause and a next check |
| [Refactor without changing behaviour](prompts/coding/refactor-safely.md) | Small, tested steps with behaviour held fixed |
| [Review a diff for real bugs](prompts/coding/review-diff.md) | A code review that skips style and shows how each bug happens |
| [Write a safe database migration](prompts/coding/safe-migration.md) | A step-by-step migration that keeps the old code working |
| [Check code for security holes](prompts/coding/security-check.md) | Looks for reachable weaknesses and skips theory |
| [Simplify a piece of code](prompts/coding/simplify-code.md) | Removes needless layers and says why each can go |
| [Build a small feature](prompts/coding/small-feature.md) | Adds a feature in the style of the existing code with no extras |
| [Speed up a slow SQL query](prompts/coding/speed-up-query.md) | Works from the query plan instead of guessing at indexes |
| [Move code to another language](prompts/coding/translate-code.md) | Ports behaviour and flags where the languages differ |
| [Upgrade a dependency](prompts/coding/upgrade-dependency.md) | Finds the breaking changes that touch your code |
| [Record a technical decision](prompts/coding/write-adr.md) | One page on what was chosen, what lost, and why |
| [Write a commit message](prompts/coding/write-commit-message.md) | Says why the change was made, not just what changed |
| [Write a pull request description](prompts/coding/write-pr-description.md) | Gives a reviewer the reason, the risk and how to test |
| [Write and explain a regular expression](prompts/coding/write-regex.md) | A pattern with examples that must and must not match |
| [Write a safe shell script](prompts/coding/write-shell-script.md) | A script that checks first and can be run twice |

### Data

| Prompt | What it does |
|---|---|
| [Challenge an analysis](prompts/data/check-analysis.md) | Looks for other explanations before you present |
| [Choose the right chart](prompts/data/choose-chart.md) | Picks a chart from the point you want to make |
| [Plan a data clean-up](prompts/data/clean-dataset.md) | Lists problems and rules before changing any value |
| [Write a data dictionary](prompts/data/data-dictionary.md) | Documents each column and marks what is unknown |
| [Define a metric](prompts/data/define-metric.md) | Removes the gaps that let two teams get two numbers |
| [Explain why a number moved](prompts/data/explain-number-change.md) | Checks for broken data before looking for causes |
| [Explain a SQL query](prompts/data/explain-query.md) | Says what a query really returns, including its traps |
| [Take a first look at a dataset](prompts/data/explore-dataset.md) | Checks what the data can and cannot answer |
| [Extract structured fields from a document](prompts/data/extract-structured-fields.md) | Strict JSON extraction with a confidence for each field and no invented values |
| [Plan an A/B test](prompts/data/plan-ab-test.md) | Fixes the question and stopping rule before the start |
| [Write a spreadsheet formula](prompts/data/spreadsheet-formula.md) | A formula with an explanation and test values |
| [Write SQL from a question](prompts/data/write-sql.md) | States its assumptions and guards against double counting |

### Learning

| Prompt | What it does |
|---|---|
| [Check my working](prompts/learning/check-my-work.md) | Finds the first mistake without giving the answer away |
| [Explain something simply](prompts/learning/explain-simply.md) | Builds from what you know and admits where it simplifies |
| [Make flashcards](prompts/learning/flashcards.md) | Small, clear cards from your own notes |
| [Learn from a mistake](prompts/learning/learn-from-mistakes.md) | Turns something that went wrong into one change |
| [Practise a language](prompts/learning/practice-conversation.md) | A conversation at your level with light corrections |
| [Quiz me](prompts/learning/quiz-me.md) | Asks one question at a time and adapts |
| [Make a study plan](prompts/learning/study-plan.md) | A plan based on practice and on the time you have |
| [Teach it back](prompts/learning/teach-it-back.md) | You explain and it finds the gaps |

### Product

| Prompt | What it does |
|---|---|
| [Study a competitor](prompts/product/competitor-review.md) | Learns from a rival with sources and no guessing |
| [Answer an unhappy customer](prompts/product/customer-reply.md) | A helpful reply that promises only what is true |
| [Write interface text](prompts/product/interface-text.md) | Buttons, errors and empty screens that help |
| [Write a landing page](prompts/product/landing-page.md) | Clear copy built from facts you can prove |
| [Write a problem statement](prompts/product/problem-statement.md) | Describes the problem without sneaking in the solution |
| [Write release notes](prompts/product/release-notes.md) | Tells users what changed for them |
| [Find the smallest useful version](prompts/product/smallest-version.md) | Cuts an idea down to what tests the main doubt |
| [Write user stories](prompts/product/user-stories.md) | Small stories with checks anyone can test |
| [Review a screen](prompts/product/ux-review.md) | Walks through a screen as a first-time user |
| [Write a short product brief](prompts/product/write-prd.md) | One or two pages a team can start from |

### Research

| Prompt | What it does |
|---|---|
| [Find themes in feedback](prompts/research/analyze-feedback.md) | Groups comments and keeps the count and the quotes |
| [Argue both sides](prompts/research/argue-both-sides.md) | The strongest honest case for each side of a question |
| [Compare options for a decision](prompts/research/compare-options.md) | A comparison built on your needs, not on feature lists |
| [Compare sources that disagree](prompts/research/compare-sources.md) | Shows where sources differ and why they might |
| [Context sheet for a repeated job](prompts/research/context-sheet.md) | Gives a chat or project the fixed facts, current state and examples it needs |
| [Check the facts in a draft](prompts/research/fact-check.md) | Lists every claim and tries to verify each one |
| [Prepare interview questions](prompts/research/interview-questions.md) | Open questions that get stories rather than opinions |
| [Scan a market or field](prompts/research/landscape-scan.md) | Maps who does what and what nobody covers |
| [Read a research paper](prompts/research/read-paper.md) | Explains what was tested and what was not |
| [Research brief](prompts/research/research-brief.md) | Makes a web-research answer show its searches, sample and gaps |
| [Summarise a long text](prompts/research/summarize-article.md) | Keeps the claims, the evidence and the doubts apart |

### Testing

| Prompt | What it does |
|---|---|
| [Check a page for accessibility](prompts/testing/accessibility-check.md) | Looks at keyboard, screen reader and contrast problems |
| [Write a clear bug report](prompts/testing/bug-report.md) | Turns messy notes into steps someone else can follow |
| [Plan an exploratory test session](prompts/testing/exploratory-session.md) | A one-hour hunt aimed at likely weak spots |
| [Fix a flaky test](prompts/testing/fix-flaky-test.md) | Finds the source of randomness instead of retrying |
| [Make realistic test data](prompts/testing/realistic-test-data.md) | Invented records that include awkward cases |
| [Review a test suite](prompts/testing/review-tests.md) | Finds tests that pass whatever the code does |
| [Get test cases from a requirement](prompts/testing/test-cases-from-spec.md) | Finds the cases the requirement forgot |
| [Write unit tests that can fail](prompts/testing/write-unit-tests.md) | Tests behaviour, not the shape of the code |

### Work

| Prompt | What it does |
|---|---|
| [Write a decision memo](prompts/work/decision-memo.md) | One page that lets someone say yes or no |
| [Give useful feedback](prompts/work/give-feedback.md) | Specific feedback a person can act on |
| [Prepare for a hard conversation](prompts/work/hard-conversation.md) | Facts, likely replies and an opening line |
| [Write an incident review](prompts/work/incident-review.md) | Looks at causes in the system, not at who to blame |
| [Plan a meeting](prompts/work/meeting-agenda.md) | An agenda built around decisions, or a case for not meeting |
| [Turn a transcript into notes](prompts/work/meeting-notes.md) | Decisions and actions without invented agreement |
| [Prepare a negotiation](prompts/work/negotiate.md) | Limits, trades and answers ready before you sit down |
| [Run a pre-mortem](prompts/work/premortem.md) | Imagines the failure while you can still avoid it |
| [Sort a task list](prompts/work/prioritize-tasks.md) | Finds what matters today and what to drop |
| [Break down a project](prompts/work/project-plan.md) | Steps, dependencies and the first thing to test |
| [Reply to an email](prompts/work/reply-to-email.md) | Answers every question and keeps your position |
| [Say no politely](prompts/work/say-no.md) | A clear refusal that leaves the door as open as you want |
| [Write a status update](prompts/work/status-update.md) | Leads with what changed and what you need |
| [Document a procedure](prompts/work/write-procedure.md) | Written steps that work when you are away |

### Writing

| Prompt | What it does |
|---|---|
| [Change the tone](prompts/writing/change-tone.md) | Moves the tone and leaves the message alone |
| [Get an honest critique](prompts/writing/critique-draft.md) | Finds the biggest problems instead of polishing |
| [Draft from rough notes](prompts/writing/draft-from-notes.md) | Turns notes into prose without inventing anything |
| [Edit for clarity](prompts/writing/edit-for-clarity.md) | Shortens and clears up text but keeps your voice |
| [Write honest headlines](prompts/writing/headline-options.md) | Clear titles that the text can back up |
| [Write a how-to guide](prompts/writing/how-to-guide.md) | Steps a beginner can follow without help |
| [Write in my own style](prompts/writing/match-my-style.md) | Learns from samples and names what it copied |
| [Outline an article](prompts/writing/outline-article.md) | A structure where each section earns its place |
| [Rewrite in plain language](prompts/writing/plain-language.md) | Makes expert text readable without making it wrong |
| [Turn an article into a short post](prompts/writing/social-post.md) | One idea from a longer piece, honestly told |
| [Write a short talk](prompts/writing/speech-or-talk.md) | Spoken words for a real room and a real length |
| [Translate naturally](prompts/writing/translate-naturally.md) | A translation that reads as if written in that language |
| [Write an FAQ](prompts/writing/write-faq.md) | Answers the questions people really ask |
<!-- index:end -->

## Licence

[MIT](LICENSE). Use the prompts anywhere; keep the copyright notice.
