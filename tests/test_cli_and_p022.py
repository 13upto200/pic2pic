"""Headless CLI, P-022 compliance, and privacy/repository hygiene tests for pic2pic."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

import pic2pic

REPO_ROOT = Path(__file__).resolve().parent.parent


def _make_sample_png(path: Path, rgba: tuple[int, int, int, int] = (200, 40, 40, 0)) -> Path:
    img = Image.new("RGBA", (32, 32), rgba)
    for x in range(16):
        for y in range(16):
            img.putpixel((x, y), (30, 120, 220, 255))
    img.save(path, format="PNG")
    return path


def test_cli_formats_json_lists_inputs_and_outputs(capsys) -> None:
    rc = pic2pic.main(["formats", "--json"])
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["version"] == pic2pic.__version__
    assert ".png" in payload["input_extensions"]
    tokens = [item["token"] for item in payload["output_formats"]]
    assert tokens == list(pic2pic.FORMATS.keys())


def test_cli_convert_file_and_collision_protection(tmp_path: Path, capsys) -> None:
    src = _make_sample_png(tmp_path / "logo.png")

    rc1 = pic2pic.main(["convert", "--file", str(src), "--to", "jpg", "webp", "--json"])
    assert rc1 == 0
    payload1 = json.loads(capsys.readouterr().out)
    assert payload1["ok"] is True
    assert payload1["converted_outputs"] == 2
    assert (tmp_path / "logo_jpg.jpg").is_file()
    assert (tmp_path / "logo_webp.webp").is_file()

    # Second run must not overwrite existing outputs; collision suffix _2 must be created
    rc2 = pic2pic.main(["convert", "--file", str(src), "--to", "jpg", "--json"])
    assert rc2 == 0
    _ = json.loads(capsys.readouterr().out)
    assert (tmp_path / "logo_jpg_2.jpg").is_file()


def test_cli_convert_folder_and_error_contracts(tmp_path: Path, monkeypatch, capsys) -> None:
    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()
    assert pic2pic.main(["convert", "--folder", str(empty_dir), "--to", "png", "--json"]) == 1
    empty_payload = json.loads(capsys.readouterr().out)
    assert empty_payload["ok"] is False

    # Missing file -> Exit 1
    assert pic2pic.main(["convert", "--file", str(tmp_path / "missing.png"), "--to", "png", "--json"]) == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False

    # Unsupported extension -> Exit 1
    txt = tmp_path / "note.txt"
    txt.write_text("hello", encoding="utf-8")
    assert pic2pic.main(["convert", "--file", str(txt), "--to", "png", "--json"]) == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False

    # Invalid format token -> Exit 2 (argparse)
    valid = _make_sample_png(tmp_path / "ok.png")
    assert pic2pic.main(["convert", "--file", str(valid), "--to", "not_a_fmt"]) == 2

    # Recursive folder conversion
    sub = tmp_path / "batch" / "sub"
    sub.mkdir(parents=True)
    _make_sample_png(sub / "item.png")
    rc = pic2pic.main(["convert", "--folder", str(tmp_path / "batch"), "--to", "jpg", "--json"])
    assert rc == 0
    folder_payload = json.loads(capsys.readouterr().out)
    assert folder_payload["ok"] is True
    assert folder_payload["total_files"] == 1
    assert (sub / "item_jpg.jpg").is_file()


def test_cli_subprocess_smoke(tmp_path: Path) -> None:
    ver = subprocess.run(
        [sys.executable, str(REPO_ROOT / "pic2pic.py"), "--version"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert ver.returncode == 0
    assert f"pic2pic {pic2pic.__version__}" in ver.stdout

    src = _make_sample_png(tmp_path / "cli_smoke.png")
    res = subprocess.run(
        [sys.executable, str(REPO_ROOT / "pic2pic.py"), "convert", "--file", str(src), "--to", "webp", "--json"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert res.returncode == 0
    payload = json.loads(res.stdout)
    assert payload["ok"] is True
    assert (tmp_path / "cli_smoke_webp.webp").is_file()


def test_p022_entrypoints_and_tracked_privacy_hygiene() -> None:
    for fname in ("SKILL.md", "llms.txt", "llm.txt", "CODE_OF_CONDUCT.md"):
        assert (REPO_ROOT / fname).is_file(), f"Missing {fname}"

    skill = (REPO_ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert "0.2.4" in skill
    assert "13upto200/pic2pic" in skill
    assert "convert --file" in skill

    llm = (REPO_ROOT / "llm.txt").read_text(encoding="utf-8")
    assert "llms.txt" in llm and "SKILL.md" in llm

    if not (REPO_ROOT / ".git").exists():
        return

    tracked = subprocess.run(
        ["git", "ls-files"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    ).stdout.splitlines()

    forbidden_exact = {
        "AUFGABEN.txt",
        "AUFGABEN.md",
        "TODO.md",
        "DONE.md",
        "MARKETING-" + "LOG.txt",
        "Feature_Analyse_pic2pic.md",
    }
    secret_rx = re.compile(
        r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16})\b"
        r"|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    )
    local_dev_rx = re.compile(r"(?i)[A-Z]:[\\/]+_Local" + r"_DEV(?:[\\/]|$)")
    host_rx = re.compile(r"\b(?:ASUS|WORKSTATION|DESKTOP|LAPTOP|MACSTUDIO)-[A-Z0-9][A-Z0-9-]*\b")
    win_home_rx = re.compile(r"(?i)[A-Z]:[\\/]+Users[\\/]+(?![<>%$.])[A-Za-z0-9_.-]+")

    legacy_tokens = (
        "doc-" + "bricks",
        "open-" + "bricks",
        "ell" + "mos",
        "marketing-" + "log.txt",
        "usr_" + "pdfunlock",
    )

    for rel in tracked:
        assert rel not in forbidden_exact, f"Forbidden internal file tracked: {rel}"
        assert not rel.startswith("_reports/"), f"Internal report tracked: {rel}"
        assert not rel.startswith("BCO."), f"Legacy temp icon tracked: {rel}"
        assert not rel.lower().endswith((".exe", ".msi", ".msix", ".db", ".pem", ".key")), (
            f"Forbidden binary/key tracked: {rel}"
        )

        p = REPO_ROOT / rel
        if p.is_file() and (p.name == ".gitignore" or p.suffix.lower() in {".py", ".md", ".txt", ".toml", ".json", ".yml", ".yaml", ".bat", ".svg", ".html"}):
            content = p.read_text(encoding="utf-8")
            assert not secret_rx.search(content), f"Secret pattern in {rel}"
            assert not local_dev_rx.search(content), f"Local dev path in {rel}"
            assert not host_rx.search(content), f"Host device name in {rel}"
            assert not win_home_rx.search(content), f"Windows home path in {rel}"
            lowered = content.lower()
            for tok in legacy_tokens:
                if tok == "marketing-" + "log.txt" and rel == ".gitignore":
                    continue
                assert tok not in lowered, f"Legacy reference ({tok}) in {rel}"
