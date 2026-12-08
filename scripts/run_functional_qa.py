"""Run pic2pic's full headless QA and write a machine-readable receipt."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import importlib.util
import json
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, __version__ as pillow_version

ROOT = Path(__file__).resolve().parents[1]
SUMMARY_COUNT = re.compile(r"(\d+) (passed|failed|skipped|xfailed|xpassed|errors?)")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _optional_version(package: str) -> str | None:
    try:
        return importlib.metadata.version(package)
    except importlib.metadata.PackageNotFoundError:
        return None


def _summary(stdout: str) -> tuple[str, dict[str, int]]:
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    summary = lines[-1] if lines else "no pytest summary"
    parsed = {name: int(value) for value, name in SUMMARY_COUNT.findall(summary)}
    counts = {
        name: parsed.get(name, 0)
        for name in ("passed", "failed", "skipped", "errors", "xfailed", "xpassed")
    }
    return summary, counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "QA_FUNCTIONAL.json")
    args = parser.parse_args()

    compile_result = subprocess.run(
        [sys.executable, "-m", "py_compile", "pic2pic.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    pytest_command = [sys.executable, "-m", "pytest", "-q", "-ra", "-p", "no:cacheprovider"]
    pytest_result = subprocess.run(
        pytest_command,
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    print(pytest_result.stdout, end="")
    if pytest_result.stderr:
        print(pytest_result.stderr, file=sys.stderr, end="")

    summary, counts = _summary(pytest_result.stdout)
    test_files = sorted((ROOT / "tests").glob("test_*.py"))
    tracked_inputs = [
        ROOT / "pic2pic.py",
        ROOT / "requirements.txt",
        ROOT / "requirements-test.txt",
        ROOT / "scripts" / "run_functional_qa.py",
        *test_files,
    ]
    report = {
        "schema": "pic2pic-functional-qa-v1",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": platform.python_version(),
            "pillow": pillow_version,
            "pytest": _optional_version("pytest"),
            "tkinterdnd2": _optional_version("tkinterdnd2"),
            "avif_registered": Image.registered_extensions().get(".avif") == "AVIF",
        },
        "commands": {
            "compile": f"{Path(sys.executable).name} -m py_compile pic2pic.py",
            "pytest": f"{Path(sys.executable).name} -m pytest -q -ra -p no:cacheprovider",
        },
        "results": {
            "compile_exit": compile_result.returncode,
            "pytest_exit": pytest_result.returncode,
            "pytest_summary": summary,
            "counts": counts,
            "collected": sum(counts.values()),
        },
        "optional_gates": {
            "avif": "tested" if Image.registered_extensions().get(".avif") == "AVIF" else "skipped",
            "tkinterdnd2": "installed" if importlib.util.find_spec("tkinterdnd2") else "not-installed-optional",
        },
        "separate_gates": {
            "gui_visual_acceptance": "not-run",
            "packaged_exe_process": "not-run",
            "desktop_keyboard_screenreader": "not-run",
        },
        "provenance": "Synthetic tests authored in the canonical clone; no foreign test or fixture slice adopted.",
        "sha256": {str(path.relative_to(ROOT)).replace("\\", "/"): _sha256(path) for path in tracked_inputs},
    }
    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"QA_RECEIPT={output.relative_to(ROOT)}")
    return 0 if compile_result.returncode == 0 and pytest_result.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
