"""Headless functional QA for pic2pic's conversion and worker contracts.

All images are generated in pytest-managed temporary directories. No user
images or foreign fixtures are read or adopted.
"""

from __future__ import annotations

import queue
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image

import pic2pic


NON_OPTIONAL_TARGETS = {
    "jpg": (".jpg", "JPEG"),
    "jpeg": (".jpeg", "JPEG"),
    "png": (".png", "PNG"),
    "gif": (".gif", "GIF"),
    "ico": (".ico", "ICO"),
    "webp": (".webp", "WEBP"),
    "bmp": (".bmp", "BMP"),
    "tiff": (".tiff", "TIFF"),
}


def _rgba_image(path: Path, size: tuple[int, int] = (64, 64)) -> Path:
    image = Image.new("RGBA", size, (0, 0, 0, 0))
    for x in range(size[0] // 2):
        for y in range(size[1] // 2):
            image.putpixel((x, y), (220, 20, 20, 255))
    image.save(path, format="PNG")
    return path


def _drain(messages: queue.Queue) -> list[tuple]:
    result = []
    while not messages.empty():
        result.append(messages.get_nowait())
    return result


def test_safe_output_path_never_overwrites_collisions(tmp_path: Path) -> None:
    (tmp_path / "foto_jpg.jpg").write_bytes(b"first")
    (tmp_path / "foto_jpg_2.jpg").write_bytes(b"second")

    result = pic2pic.safe_output_path(tmp_path, "foto", "jpg", ".jpg")

    assert result == tmp_path / "foto_jpg_3.jpg"
    assert (tmp_path / "foto_jpg.jpg").read_bytes() == b"first"
    assert (tmp_path / "foto_jpg_2.jpg").read_bytes() == b"second"


def test_input_filter_and_recursive_folder_walk(tmp_path: Path) -> None:
    nested = tmp_path / "Unterordner"
    nested.mkdir()
    accepted = {
        _rgba_image(tmp_path / "eins.PNG"),
        _rgba_image(nested / "zwei.webp"),
    }
    (tmp_path / "kein-bild.txt").write_text("synthetic", encoding="utf-8")
    (nested / "fake.png").mkdir()

    found = set(pic2pic.iter_image_files_in_folder(tmp_path))

    assert found == accepted
    assert all(pic2pic.is_image_file(path) for path in accepted)
    assert not pic2pic.is_image_file(tmp_path / "kein-bild.txt")
    assert not pic2pic.is_image_file(nested / "fake.png")


def test_png_and_jpeg_alpha_handling(tmp_path: Path) -> None:
    source = _rgba_image(tmp_path / "alpha.png")

    ok, failed, errors = pic2pic.convert_image_to_formats(source, ["png", "jpg"])

    assert (ok, failed, errors) == (2, 0, [])
    with Image.open(tmp_path / "alpha_png.png") as png:
        assert png.mode == "RGBA"
        assert png.getpixel((63, 63))[3] == 0
    with Image.open(tmp_path / "alpha_jpg.jpg") as jpeg:
        assert jpeg.mode == "RGB"
        assert all(channel >= 245 for channel in jpeg.getpixel((63, 63)))


@pytest.mark.parametrize(
    ("target", "extension", "pil_format"),
    [(target, *details) for target, details in NON_OPTIONAL_TARGETS.items()],
)
def test_non_optional_output_format_matrix(
    tmp_path: Path,
    target: str,
    extension: str,
    pil_format: str,
) -> None:
    source = _rgba_image(tmp_path / f"matrix-{target}.png")

    ok, failed, errors = pic2pic.convert_image_to_formats(source, [target])

    assert (ok, failed, errors) == (1, 0, [])
    output = tmp_path / f"matrix-{target}_{target}{extension}"
    assert output.exists() and output.stat().st_size > 0
    with Image.open(output) as converted:
        assert converted.format == pil_format


@pytest.mark.skipif(
    Image.registered_extensions().get(".avif") != "AVIF",
    reason="AVIF is optional and unavailable in this Pillow build",
)
def test_optional_avif_when_registered(tmp_path: Path) -> None:
    source = _rgba_image(tmp_path / "optional.png")

    ok, failed, errors = pic2pic.convert_image_to_formats(source, ["avif"])

    assert (ok, failed, errors) == (1, 0, [])
    with Image.open(tmp_path / "optional_avif.avif") as converted:
        assert converted.format == "AVIF"


def test_invalid_image_and_unknown_target_are_bounded_errors(tmp_path: Path) -> None:
    invalid = tmp_path / "defekt.png"
    invalid.write_bytes(b"not an image")
    valid = _rgba_image(tmp_path / "valid.png")

    invalid_result = pic2pic.convert_image_to_formats(invalid, ["png", "jpg"])
    unknown_result = pic2pic.convert_image_to_formats(valid, ["not-a-format"])

    assert invalid_result[0:2] == (0, 2)
    assert len(invalid_result[2]) == 1
    assert invalid_result[2][0].startswith("Nicht lesbar:")
    assert unknown_result == (0, 1, ["Unbekanntes Zielformat: not-a-format"])
    assert not list(tmp_path.glob("valid_not-a-format*"))


def test_worker_batch_emits_pending_success_warning_and_done(tmp_path: Path) -> None:
    valid = _rgba_image(tmp_path / "valid.png")
    invalid = tmp_path / "invalid.png"
    invalid.write_bytes(b"not an image")
    messages: queue.Queue = queue.Queue()
    worker = SimpleNamespace(
        items={
            "valid": {"path": str(valid), "processed": False},
            "invalid": {"path": str(invalid), "processed": False},
            "done": {"path": str(valid), "processed": True},
        },
        ui_queue=messages,
    )

    pic2pic.ImageConverterApp._worker_process(worker, ["png"])
    emitted = _drain(messages)

    assert emitted[:4] == [
        ("update_status", "valid", pic2pic.STATUS_PENDING, ""),
        ("update_status", "valid", pic2pic.STATUS_OK, "1 erstellt"),
        ("mark_processed", "valid"),
        ("update_status", "invalid", pic2pic.STATUS_PENDING, ""),
    ]
    assert emitted[4][:3] == ("update_status", "invalid", pic2pic.STATUS_WARN)
    assert emitted[4][3].startswith("Fehler: Nicht lesbar:")
    assert emitted[5:] == [
        ("mark_processed", "invalid"),
        ("processing_done", None),
    ]


def test_tkinterdnd2_is_an_explicit_optional_gate() -> None:
    assert isinstance(pic2pic.HAS_DND, bool)
    if pic2pic.HAS_DND:
        assert pic2pic.TkinterDnD is not None
        assert pic2pic.DND_FILES is not None
    else:
        assert pic2pic.TkinterDnD is None
        assert pic2pic.DND_FILES is None
