"""Regression tests for alpha compositing, DnD path parsing, CLI normalization, and queue deduplication."""

from __future__ import annotations

import json
import os
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image

import pic2pic


def _save_rgba_corner(path: Path, size: tuple[int, int] = (24, 24)) -> Path:
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    for x in range(size[0] // 2):
        for y in range(size[1] // 2):
            img.putpixel((x, y), (200, 40, 40, 255))
    img.save(path, format="PNG")
    return path


def _save_la_corner(path: Path, size: tuple[int, int] = (24, 24)) -> Path:
    img = Image.new("LA", size, (0, 0))
    for x in range(size[0] // 2):
        for y in range(size[1] // 2):
            img.putpixel((x, y), (180, 255))
    img.save(path, format="PNG")
    return path


def _save_palette_transparent(path: Path, size: tuple[int, int] = (24, 24)) -> Path:
    img = Image.new("P", size, 0)
    palette = [0, 0, 0, 20, 120, 220] + [0] * (256 * 3 - 6)
    img.putpalette(palette)
    for x in range(size[0] // 2):
        for y in range(size[1] // 2):
            img.putpixel((x, y), 1)
    img.save(path, format="PNG", transparency=0)
    return path


def test_has_alpha_covers_extended_pillow_modes() -> None:
    assert pic2pic.has_alpha(Image.new("RGBA", (4, 4), (0, 0, 0, 0))) is True
    assert pic2pic.has_alpha(Image.new("LA", (4, 4), (0, 0))) is True
    assert pic2pic.has_alpha(Image.new("PA", (4, 4))) is True
    assert pic2pic.has_alpha(Image.new("RGBa", (4, 4))) is True
    assert pic2pic.has_alpha(Image.new("La", (4, 4))) is True

    p_trans = Image.new("P", (4, 4), 0)
    p_trans.info["transparency"] = 0
    assert pic2pic.has_alpha(p_trans) is True

    assert pic2pic.has_alpha(Image.new("RGB", (4, 4), (10, 20, 30))) is False
    assert pic2pic.has_alpha(Image.new("L", (4, 4), 128)) is False
    assert pic2pic.has_alpha(Image.new("P", (4, 4), 0)) is False


def test_bmp_alpha_flattens_onto_white_not_black(tmp_path: Path) -> None:
    src = _save_rgba_corner(tmp_path / "logo.png")
    ok, fail, errs = pic2pic.convert_image_to_formats(src, ["bmp"])
    assert (ok, fail, errs) == (1, 0, [])

    with Image.open(tmp_path / "logo_bmp.bmp") as out:
        assert out.mode == "RGB"
        bg_pixel = out.getpixel((23, 23))
        fg_pixel = out.getpixel((2, 2))
        assert bg_pixel == (255, 255, 255)
        assert fg_pixel == (200, 40, 40)


@pytest.mark.parametrize("fmt,ext", [("jpg", ".jpg"), ("bmp", ".bmp")])
def test_la_and_palette_transparency_flatten_onto_white(tmp_path: Path, fmt: str, ext: str) -> None:
    la_src = _save_la_corner(tmp_path / "gray_alpha.png")
    p_src = _save_palette_transparent(tmp_path / "palette_alpha.png")

    assert pic2pic.convert_image_to_formats(la_src, [fmt]) == (1, 0, [])
    assert pic2pic.convert_image_to_formats(p_src, [fmt]) == (1, 0, [])

    for stem in ("gray_alpha", "palette_alpha"):
        with Image.open(tmp_path / f"{stem}_{fmt}{ext}") as out:
            assert out.mode == "RGB"
            assert all(ch >= 245 for ch in out.getpixel((23, 23)))


def test_split_dnd_files_handles_braces_mixed_and_prefix_tokens() -> None:
    assert pic2pic.split_dnd_files("") == []
    assert pic2pic.split_dnd_files("   \t\n  ") == []
    assert pic2pic.split_dnd_files("a.png b.jpg") == ["a.png", "b.jpg"]
    assert pic2pic.split_dnd_files("{C:/My Images/one pic.png} C:/plain.jpg") == [
        "C:/My Images/one pic.png",
        "C:/plain.jpg",
    ]
    assert pic2pic.split_dnd_files("prefix.png{C:/with space/two.png}") == [
        "prefix.png",
        "C:/with space/two.png",
    ]
    assert pic2pic.split_dnd_files("{C:/unclosed path.png") == ["C:/unclosed path.png"]
    assert pic2pic.split_dnd_files("one.png\t{two three.png}\r\nfour.webp") == [
        "one.png",
        "two three.png",
        "four.webp",
    ]


def test_convert_uppercase_targets_and_empty_targets(tmp_path: Path) -> None:
    src = _save_rgba_corner(tmp_path / "caps.png")
    assert pic2pic.convert_image_to_formats(src, []) == (0, 0, [])

    ok, fail, errs = pic2pic.convert_image_to_formats(src, ["JPG", "Bmp"])
    assert (ok, fail, errs) == (2, 0, [])
    assert (tmp_path / "caps_jpg.jpg").is_file()
    assert (tmp_path / "caps_bmp.bmp").is_file()


def test_convert_closes_image_handle_on_save_failure(tmp_path: Path, monkeypatch) -> None:
    src = _save_rgba_corner(tmp_path / "close_check.png")
    closed = {"flag": False}
    real_open = Image.open

    def tracking_open(*args, **kwargs):
        img = real_open(*args, **kwargs)
        orig_close = img.close

        def wrapped_close():
            closed["flag"] = True
            return orig_close()

        monkeypatch.setattr(img, "close", wrapped_close)
        return img

    monkeypatch.setattr(pic2pic.Image, "open", tracking_open)
    ok, fail, errs = pic2pic.convert_image_to_formats(src, ["unknown_fmt"])
    assert ok == 0 and fail == 1 and errs
    assert closed["flag"] is True


def test_cli_accepts_case_insensitive_and_deduplicates_targets(tmp_path: Path, capsys) -> None:
    src = _save_rgba_corner(tmp_path / "cli_caps.png")
    rc = pic2pic.main(["convert", "--file", str(src), "--to", "JPG", "jpg", "WebP", "--json"])
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["targets"] == ["jpg", "webp"]
    assert payload["converted_outputs"] == 2
    assert (tmp_path / "cli_caps_jpg.jpg").is_file()
    assert (tmp_path / "cli_caps_webp.webp").is_file()


def test_cli_rejects_symlink_file_if_supported(tmp_path: Path, capsys) -> None:
    real = _save_rgba_corner(tmp_path / "real.png")
    link = tmp_path / "link.png"
    try:
        os.symlink(real, link)
    except (OSError, NotImplementedError):
        pytest.skip("OS user lacks symlink privilege")

    rc = pic2pic.main(["convert", "--file", str(link), "--to", "png", "--json"])
    assert rc == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False


def test_cli_rejects_symlink_file_mocked(tmp_path: Path, monkeypatch, capsys) -> None:
    real = _save_rgba_corner(tmp_path / "real_mock.png")
    orig_is_symlink = Path.is_symlink

    def fake_is_symlink(self: Path) -> bool:
        if self == real:
            return True
        return orig_is_symlink(self)

    monkeypatch.setattr(Path, "is_symlink", fake_is_symlink)
    rc = pic2pic.main(["convert", "--file", str(real), "--to", "png", "--json"])
    assert rc == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False


def test_add_paths_skips_unprocessed_duplicates_and_readds_processed(tmp_path: Path) -> None:
    img = _save_rgba_corner(tmp_path / "dup.png")
    inserted: list[tuple] = []

    class FakeTree:
        def __init__(self) -> None:
            self._n = 0

        def insert(self, _parent, _end, values):
            self._n += 1
            iid = f"I{self._n:03d}"
            inserted.append((iid, values))
            return iid

    stub = SimpleNamespace(items={}, tree=FakeTree())
    pic2pic.ImageConverterApp._add_paths(stub, [img, img])
    assert len(stub.items) == 1

    first_id = next(iter(stub.items))
    stub.items[first_id]["processed"] = True
    pic2pic.ImageConverterApp._add_paths(stub, [img])
    assert len(stub.items) == 2
    assert len(inserted) == 2
