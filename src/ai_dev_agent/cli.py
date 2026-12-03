"""Command line entry point: ai-dev-agent run --issue 42"""

import argparse

from .planner import Task
from .runner import run


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ai-dev-agent")
    sub = parser.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run the agent on an issue")
    r.add_argument("--issue", type=int, required=True)
    r.add_argument("--title", default="untitled task")
    args = parser.parse_args(argv)

    result = run(Task(issue=args.issue, title=args.title))
    for station in result["stations"]:
        print(f"[{station}] ok")
    print(f"branch: {result['branch']}")
    print(result["status"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
