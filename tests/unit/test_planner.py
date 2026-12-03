from ai_dev_agent.planner import Task, make_plan


def test_each_line_becomes_a_step():
    plan = make_plan(Task(1, "Fix login", "- check token\n- add retry\n"))
    assert plan.steps == ["check token", "add retry"]
    assert len(plan.tests) == 2


def test_empty_body_falls_back_to_title():
    assert make_plan(Task(2, "Bump version")).steps == ["Bump version"]
