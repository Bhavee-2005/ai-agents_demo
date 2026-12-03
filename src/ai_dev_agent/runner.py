"""Test, Review and Ship stations: move a task along the line."""

from . import STATIONS
from .coder import apply, branch_name
from .planner import Task, make_plan


def run(task: Task) -> dict:
    plan = make_plan(task)
    commits = apply(plan)
    return {
        "branch": branch_name(plan),
        "steps": plan.steps,
        "commits": commits,
        "stations": list(STATIONS),
        "status": "pull request ready for review",
    }
