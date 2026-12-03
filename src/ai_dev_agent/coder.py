"""Code station: apply each step of a plan on a fresh branch."""

from .planner import Plan


def branch_name(plan: Plan) -> str:
    slug = "-".join(plan.task.title.lower().split())[:40].strip("-")
    return f"agent/{plan.task.issue}-{slug}"


def apply(plan: Plan) -> list[str]:
    """Return one commit message per step. Real edits plug in here."""
    return [f"step {i}: {step}" for i, step in enumerate(plan.steps, 1)]
