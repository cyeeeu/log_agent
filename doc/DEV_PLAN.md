# Log Agent Development Plan

## Phase 1: Todo CLI

Status: implemented.

Phase 1 provides a local command-line todo workflow backed by SQLite.

Implemented commands:

- `todo add "task title" --priority P1 --domain "IC verification"`
- `todo today`
- `todo done <todo_id>`
- `todo rollover`
- `todo list`

Implemented modules:

- `src/log_agent/db.py`: SQLite connection and schema setup
- `src/log_agent/todo.py`: todo data model and persistence operations
- `src/log_agent/cli.py`: Typer CLI and Rich table rendering
- `scripts/smoke_test.py`: end-to-end smoke test with a temporary database

## Phase 2: Inbox Capture

Planned.

Goals:

- Capture short notes from the CLI.
- Store raw entries with timestamps and optional domain labels.
- Keep inbox storage local and inspectable.
- Prepare entries for later classification and todo extraction.

Candidate commands:

- `log add "note text"`
- `log inbox`
- `log archive <entry_id>`

## Phase 3: Classification And Knowledge Cards

Planned.

Goals:

- Classify captured entries by domain.
- Extract candidate todos from notes.
- Generate Markdown knowledge cards from selected entries.
- Preserve links between raw inbox entries, todos, and generated cards.

## Phase 4: Summaries

Planned.

Goals:

- Generate daily summaries from completed todos and captured notes.
- Generate weekly digests grouped by domain.
- Export summaries as Markdown.
