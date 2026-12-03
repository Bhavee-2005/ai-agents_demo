from ai_dev_agent.coder import apply, branch_name
from ai_dev_agent.planner import Task, make_plan


def test_branch_name():
    plan = make_plan(Task(42, "Fix Login Bug"))
    assert branch_name(plan) == "agent/42-fix-login-bug"


def test_one_commit_per_step():
    plan = make_plan(Task(3, "x", "a\nb\nc"))
    assert apply(plan) == ["step 1: a", "step 2: b", "step 3: c"]
