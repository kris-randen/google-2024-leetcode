"""Launch and manage repeatable interview practice attempts."""
import argparse
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROBLEMS = ROOT / "problems"
ATTEMPTS = ROOT / "attempts"
STAGE_TIMES = (0, 5, 13)
DURATION = 20 * 60


def problems():
    return {p.name.split("-", 1)[0]: p for p in sorted(PROBLEMS.iterdir()) if p.is_dir()}


def problem_for(value):
    key = value.zfill(2)
    problem = problems().get(key)
    if problem is None:
        raise ValueError("Unknown problem. Run 'python3 practice.py list'.")
    return problem


def write_metadata(attempt, metadata):
    pending = attempt / ".attempt.json.tmp"
    pending.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    pending.replace(attempt / ".attempt.json")


def load_attempt(value):
    attempt = Path(value)
    if attempt.parent == Path("."):
        attempt = ATTEMPTS / attempt
    attempt = attempt.resolve()
    if attempt.parent != ATTEMPTS.resolve() or not (attempt / ".attempt.json").is_file():
        raise ValueError(f"Unknown attempt: {value}. Run 'python3 practice.py history'.")
    metadata = json.loads((attempt / ".attempt.json").read_text(encoding="utf-8"))
    return attempt, metadata


def elapsed(metadata):
    return max(0, int((metadata["finished_at"] or time.time()) - metadata["started_at"]))


def clock(seconds):
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def reveal(attempt, metadata, stage):
    problem = problem_for(metadata["problem"])
    shutil.copyfile(problem / "rounds" / f"{stage}.md", attempt / f"PART_{stage}.md")
    shutil.copyfile(
        problem / "checks" / f"test_part_{stage}.py",
        attempt / "tests" / f"test_part_{stage}.py",
    )
    metadata["stage"] = stage
    write_metadata(attempt, metadata)
    print((attempt / f"PART_{stage}.md").read_text(encoding="utf-8"))


def new_attempt(args):
    problem = problem_for(args.problem)
    key = problem.name.split("-", 1)[0]
    ATTEMPTS.mkdir(exist_ok=True)
    number = 1
    while True:
        attempt = ATTEMPTS / f"{key}-{number:03d}"
        try:
            attempt.mkdir()
        except FileExistsError:
            number += 1
        else:
            break
    try:
        shutil.copytree(problem / "starter", attempt, dirs_exist_ok=True)
        tests = attempt / "tests"
        tests.mkdir()
        (tests / "__init__.py").touch()
        metadata = {
            "problem": key,
            "label": args.label,
            "started_at": time.time(),
            "finished_at": None,
            "stage": 0,
        }
        reveal(attempt, metadata, 1)
    except Exception:
        shutil.rmtree(attempt)
        raise
    print(f"Attempt {attempt.name} · {attempt}\nThe 20-minute timer has started.")
    print(f"Edit service.py in that folder. Run: python3 practice.py check {attempt.name}")
    return 0


def check(attempt):
    print(f"Running revealed checks for {attempt.name}", flush=True)
    try:
        result = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
            cwd=attempt,
            timeout=8,
        )
    except subprocess.TimeoutExpired:
        print("Checks stopped after 8 seconds. Look for a scan over the entire time range or a stuck loop.")
        return 124
    return result.returncode


def finish(attempt, metadata):
    if metadata["finished_at"] is None:
        metadata["finished_at"] = time.time()
        write_metadata(attempt, metadata)
        (attempt / "REVIEW.md").write_text(
            f"# Attempt {attempt.name}\n\n"
            f"- Time used {clock(elapsed(metadata))}\n"
            f"- Last part opened {metadata['stage']}\n"
            "- Checks that pass\n"
            "- First bug or ambiguity I spotted\n"
            "- Invariant and complexity I explained\n"
            "- AI suggestion I verified or corrected, if applicable\n"
            "- One change for my next attempt\n",
            encoding="utf-8",
        )
    print(f"Finished {attempt.name} at {clock(elapsed(metadata))}.")
    print(f"Review: {attempt / 'REVIEW.md'}")
    return check(attempt)


def attempt_command(args):
    attempt, metadata = load_attempt(args.attempt)
    if args.command == "check":
        return check(attempt)
    if args.command == "finish":
        return finish(attempt, metadata)
    stage = metadata["stage"]
    if args.command == "next":
        if metadata["finished_at"] is not None:
            raise ValueError("This attempt is finished. Start a fresh attempt to continue.")
        if stage == len(STAGE_TIMES):
            raise ValueError("All three parts are already open.")
        target = STAGE_TIMES[stage] * 60
        if elapsed(metadata) < target:
            print(f"Opening early. Suggested reveal time {clock(target)}.")
        reveal(attempt, metadata, stage + 1)
    elif args.command == "show":
        print((attempt / f"PART_{stage}.md").read_text(encoding="utf-8"))
    else:
        used = elapsed(metadata)
        status = "finished" if metadata["finished_at"] is not None else "in progress"
        print(f"{attempt.name} · part {stage}/3 · {status} · {clock(used)} elapsed")
        if status == "in progress":
            print(f"{clock(max(0, DURATION - used))} left of the practice window.")
            if stage < len(STAGE_TIMES):
                print(f"Suggested next reveal at {clock(STAGE_TIMES[stage] * 60)} elapsed.")
    return 0


def history(args):
    key = problem_for(args.problem).name[:2] if args.problem else None
    paths = sorted(ATTEMPTS.glob("*/.attempt.json"))
    rows = []
    for path in paths:
        metadata = json.loads(path.read_text(encoding="utf-8"))
        if key is not None and key != metadata["problem"]:
            continue
        started = datetime.fromtimestamp(metadata["started_at"], timezone.utc).astimezone()
        status = "finished" if metadata["finished_at"] is not None else "open"
        rows.append(
            f"{path.parent.name}  {started:%Y-%m-%d %H:%M %Z}  "
            f"part {metadata['stage']}  {status}  {clock(elapsed(metadata))}  {metadata['label']}"
        )
    print("\n".join(rows) if rows else "No attempts yet.")
    return 0


def list_problems(_):
    for key, problem in problems().items():
        print(f"{key}  {problem.name[3:].replace('-', ' ')}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List the ten exercises").set_defaults(handler=list_problems)
    new = commands.add_parser("new", help="Start a clean timed attempt")
    new.add_argument("problem")
    new.add_argument("--label", default="", help="Optional label, such as 'cold' or 'with AI'")
    new.set_defaults(handler=new_attempt)
    for name in ("show", "next", "status", "check", "finish"):
        command = commands.add_parser(name)
        command.add_argument("attempt", help="Attempt ID such as 01-001")
        command.set_defaults(handler=attempt_command)
    past = commands.add_parser("history", help="Show saved attempts")
    past.add_argument("problem", nargs="?")
    past.set_defaults(handler=history)
    args = parser.parse_args()
    try:
        return args.handler(args)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
