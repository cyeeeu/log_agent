# Log Agent v0.1 Specification

## Purpose

Log Agent is a personal logging and knowledge-capture assistant for technical
work. The long-term target domains include IC verification, AI chips, chip
architecture, AI hardware investment, large-model research, and general
hardware/software research.

The v0.1 release intentionally keeps the product small. It implements the first
useful workflow: daily todo management from the command line.

## Product Scope

The broader Log Agent loop is:

1. Capture fragmented input.
2. Classify the input by domain and intent.
3. Generate logs or knowledge cards.
4. Extract todos.
5. Manage the daily todo list.
6. Generate daily and weekly summaries.

v0.1 implements only step 5.

## Implemented Commands

### `todo add`

Adds a new open todo due today.

```bash
todo add "Review UVM scoreboard" --priority P1 --domain "IC verification"
```

Fields:

- `title`: required task title
- `priority`: optional priority, defaults to `P2`
- `domain`: optional domain, defaults to `General`

### `todo today`

Shows open todos due today.

```bash
todo today
```

### `todo done`

Marks a todo as complete by ID.

```bash
todo done 1
```

### `todo rollover`

Moves overdue open todos to today.

```bash
todo rollover
```

### `todo list`

Shows all todos, including completed items.

```bash
todo list
```

## Data Model

Todos are stored in a local SQLite database.

Table: `todos`

| Column | Type | Notes |
| --- | --- | --- |
| `id` | integer | Primary key |
| `title` | text | Required task title |
| `priority` | text | Defaults to `P2` |
| `domain` | text | Defaults to `General` |
| `status` | text | `open` or `done` |
| `due_date` | text | ISO date string |
| `created_at` | text | ISO timestamp |
| `completed_at` | text | ISO timestamp, nullable |

Default database path:

```text
~/.log_agent/log_agent.sqlite3
```

Override path:

```bash
LOG_AGENT_DB=/tmp/log_agent.sqlite3 todo list
```

## Technical Stack

- Python 3.8+
- SQLite
- Typer
- Rich
- setuptools package layout under `src/`

## Non-Goals For v0.1

The following capabilities are part of the broader product direction but are not
implemented in v0.1:

- Inbox capture
- Automatic classification
- Knowledge-card generation
- Markdown or YAML export
- Daily summary generation
- Weekly digest generation
- LLM integration

## Verification

Run the smoke test from the project root:

```bash
python3 scripts/smoke_test.py
```

The smoke test uses a temporary database and verifies the add, today, done, and
list flows.
