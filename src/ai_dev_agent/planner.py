"""Intake and Plan stations: turn an issue into a list of steps."""

from dataclasses import dataclass, field


@dataclass
class Task:
    issue: int
    title: str
    body: str = ""


@dataclass
class Plan:
    task: Task
    steps: list[str] = field(default_factory=list)
    tests: list[str] = field(default_factory=list)


def make_plan(task: Task) -> Plan:
    """Build a plan from the issue body: each non-empty line becomes a step."""
    steps = [line.strip("-* ").strip() for line in task.body.splitlines() if line.strip()]
    if not steps:
        steps = [task.title]
    return Plan(task=task, steps=steps, tests=[f"test for: {s}" for s in steps])
