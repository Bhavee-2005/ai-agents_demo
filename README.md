# ai-dev-agent

A coding agent that takes a task from ticket to pull request. Every task travels
the same six stations: **Intake → Plan → Code → Test → Review → Ship**. The agent
opens the pull request; a person reviews it and decides whether it merges.

## Layout

```
ai-dev-agent/
├── src/ai_dev_agent/
│   ├── planner.py   # Intake + Plan: issue -> steps and tests
│   ├── coder.py     # Code: branch name, one commit per step
│   ├── runner.py    # Test, Review, Ship: moves a task along the line
│   └── cli.py       # `ai-dev-agent run --issue N`
├── tests/
│   ├── unit/        # planner and coder tests
│   └── e2e/         # CLI end-to-end test
└── pyproject.toml
```

## Run it locally

```sh
python -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
ai-dev-agent run --issue 42 --title "Fix login"
```
