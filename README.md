# Log Agent

Log Agent is a small personal workflow tool for tracking daily work items from
the command line. The current v0.1 implementation focuses on todo management:
create tasks, review today's open work, mark items complete, roll overdue work
forward, and list the full task history.

Todos are stored locally in SQLite. By default, the database lives at:

```text
~/.log_agent/log_agent.sqlite3
```

## Requirements

- Python 3.8 or newer
- pip

The package depends on Typer for the CLI and Rich for terminal output.

## Install

From the project root:

```bash
python3 -m pip install -e .
```

If the server does not have Python 3.8 or newer, `install_python38.sh` can build
Python 3.8.20 under `/usr/local`. Run it as a privileged user only when the
system Python is too old.

## Usage

Add a todo due today:

```bash
todo add "Review UVM scoreboard" --priority P1 --domain "IC verification"
```

Show open todos due today:

```bash
todo today
```

Mark a todo complete:

```bash
todo done 1
```

Move overdue open todos to today:

```bash
todo rollover
```

List all todos:

```bash
todo list
```

## Database Location

Set `LOG_AGENT_DB` to use a different SQLite file:

```bash
LOG_AGENT_DB=/tmp/log_agent.sqlite3 todo list
```

This is useful for testing or for keeping separate databases per environment.

## Smoke Test

Run the included smoke test from the project root:

```bash
python3 scripts/smoke_test.py
```

The test creates a temporary SQLite database, adds a task, checks that it appears
in today's list, marks it complete, and verifies the completed status.

## Project Layout

```text
.
├── doc/
│   └── SPEC_v0.1.md
├── scripts/
│   └── smoke_test.py
├── src/log_agent/
│   ├── cli.py
│   ├── db.py
│   └── todo.py
├── install_python38.sh
├── pyproject.toml
└── README.md
```

## Current Scope

Implemented in v0.1:

- SQLite-backed todo storage
- `todo add`
- `todo today`
- `todo done`
- `todo rollover`
- `todo list`

Planned for later versions:

- Inbox capture
- Automatic classification
- Knowledge-card generation
- Daily summaries
- Weekly digests
