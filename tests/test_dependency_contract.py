from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_runtime_and_test_dependencies_are_explicitly_separated():
    runtime = (PROJECT_ROOT / "requirements.txt").read_text(encoding="utf-8")
    test_requirements = (PROJECT_ROOT / "requirements-test.txt").read_text(
        encoding="utf-8"
    )
    runtime_entries = "\n".join(
        line for line in runtime.splitlines() if not line.strip().startswith("#")
    )

    assert "Pillow" in runtime_entries
    assert "pytest" not in runtime_entries.lower()
    assert "-r requirements.txt" in test_requirements
    assert "pytest" in test_requirements.lower()
    assert "tkinterdnd2" in runtime
