import subprocess
import sys
from pathlib import Path


def test_it_returns_exit_code_1_when_no_arguments() -> None:
    cli_path = Path(__file__).parent.parent / "cli.py"

    result = subprocess.run(
        [sys.executable, str(cli_path)], check=False, capture_output=True, text=True
    )

    assert result.returncode == 1
