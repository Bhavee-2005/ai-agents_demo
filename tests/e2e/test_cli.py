from ai_dev_agent.cli import main


def test_run_prints_every_station(capsys):
    assert main(["run", "--issue", "42", "--title", "Fix login"]) == 0
    out = capsys.readouterr().out
    for station in ("intake", "plan", "code", "test", "review", "ship"):
        assert f"[{station}] ok" in out
    assert "agent/42-fix-login" in out
