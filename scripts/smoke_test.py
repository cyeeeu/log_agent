import os
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_command(args, env):
    return subprocess.run(
        [sys.executable, "-m", "log_agent.cli", *args],
        cwd=ROOT,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )


def main() -> None:
    if sys.version_info < (3, 8):
        raise SystemExit("Smoke test requires Python 3.8 or newer.")

    with tempfile.TemporaryDirectory() as tmpdir:
        env = os.environ.copy()
        env["LOG_AGENT_DB"] = str(Path(tmpdir) / "smoke.sqlite3")
        env["PYTHONPATH"] = str(ROOT / "src")

        run_command(["add", "smoke task", "--priority", "P1", "--domain", "IC验证"], env)
        today = run_command(["today"], env)
        if "smoke task" not in today.stdout:
            raise SystemExit("Expected smoke task in `todo today` output.")

        run_command(["done", "1"], env)
        all_todos = run_command(["list"], env)
        if "done" not in all_todos.stdout:
            raise SystemExit("Expected completed todo in `todo list` output.")

    print("Smoke test passed.")


if __name__ == "__main__":
    main()
