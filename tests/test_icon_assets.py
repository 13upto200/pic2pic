from pathlib import Path
from PIL import Image

from pic2pic import ImageConverterApp

PROJECT_ROOT = Path(__file__).parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"

def test_icon_files_exist():
    expected_files = [
        PROJECT_ROOT / "pic2pic.png",
        PROJECT_ROOT / "pic2pic.ico",
        PROJECT_ROOT / "icon.png",
        PROJECT_ROOT / "icon.ico",
        PROJECT_ROOT / "DesktopIcon.png",
        PROJECT_ROOT / "DesktopIcon.ico",
        PROJECT_ROOT / "USR_pic2pic.png",
        PROJECT_ROOT / "USR_pic2pic.ico",
        PROJECT_ROOT / "favicon.ico",
        ASSETS_DIR / "icon.png",
        ASSETS_DIR / "icon.ico",
        ASSETS_DIR / "DesktopIcon.png",
        ASSETS_DIR / "DesktopIcon.ico",
        ASSETS_DIR / "USR_pic2pic.png",
        ASSETS_DIR / "USR_pic2pic.ico",
        ASSETS_DIR / "icon-512.png",
        ASSETS_DIR / "icon-192.png",
        ASSETS_DIR / "apple-touch-icon.png",
        ASSETS_DIR / "favicon.png",
        ASSETS_DIR / "favicon.ico",
    ]
    for p in expected_files:
        assert p.exists(), f"Icon file missing: {p}"
        assert p.stat().st_size > 0, f"Icon file is empty: {p}"

def test_png_icon_dimensions():
    size_checks = {
        PROJECT_ROOT / "pic2pic.png": (1024, 1024),
        PROJECT_ROOT / "icon.png": (1024, 1024),
        PROJECT_ROOT / "DesktopIcon.png": (1024, 1024),
        PROJECT_ROOT / "USR_pic2pic.png": (1024, 1024),
        ASSETS_DIR / "icon-512.png": (512, 512),
        ASSETS_DIR / "icon-192.png": (192, 192),
        ASSETS_DIR / "apple-touch-icon.png": (180, 180),
        ASSETS_DIR / "favicon.png": (32, 32),
    }
    for p, expected_size in size_checks.items():
        with Image.open(p) as img:
            assert img.size == expected_size, f"Unexpected size for {p.name}: got {img.size}, expected {expected_size}"
            assert img.format == "PNG", f"Expected PNG format for {p.name}"

def test_ico_multi_resolution():
    ico_files = [
        PROJECT_ROOT / "pic2pic.ico",
        PROJECT_ROOT / "icon.ico",
        PROJECT_ROOT / "DesktopIcon.ico",
        PROJECT_ROOT / "USR_pic2pic.ico",
        ASSETS_DIR / "icon.ico",
        ASSETS_DIR / "DesktopIcon.ico",
        ASSETS_DIR / "USR_pic2pic.ico",
        ASSETS_DIR / "app_icon.ico",
    ]
    for ico_path in ico_files:
        with Image.open(ico_path) as img:
            assert img.format == "ICO", f"Expected ICO format for {ico_path.name}"
            # Check if sizes exist
            sizes = img.info.get("sizes", set())
            assert len(sizes) >= 7, f"ICO {ico_path.name} should contain 7 resolution layers, got {len(sizes)}"

def test_app_icon_path_resolution():
    icon_path = ImageConverterApp._get_app_icon_path()
    assert icon_path is not None, "ImageConverterApp._get_app_icon_path() returned None"
    assert icon_path.exists(), f"Resolved icon path does not exist: {icon_path}"
    assert icon_path.name == "pic2pic.ico", f"Expected pic2pic.ico, got {icon_path.name}"

def test_build_contract_carries_runtime_icon():
    spec = (PROJECT_ROOT / "pic2pic.spec").read_text(encoding="utf-8")
    batch = (PROJECT_ROOT / "build_exe.bat").read_text(encoding="utf-8")

    assert 'datas=[(str(icon_path), ".")]' in spec
    assert '--add-data "%ICON%;."' in batch


def test_mobile_manifest_targets_exist_case_sensitive():
    """manifest.json darf nur auf real vorhandene Dateien zeigen.

    Windows loest Pfade case-insensitiv auf, Android/iOS und Webserver nicht.
    Der Test prueft deshalb ausdruecklich gegen die echte Schreibweise im
    Verzeichnis, nicht nur gegen Path.exists().
    """
    import json

    mobile_dir = PROJECT_ROOT / "mobile_icons"
    manifest_path = mobile_dir / "manifest.json"
    assert manifest_path.exists(), f"Manifest fehlt: {manifest_path}"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    def resolve_case_sensitive(rel: str) -> Path:
        target = mobile_dir
        for part in rel.replace("\\", "/").lstrip("./").split("/"):
            if part in ("", "."):
                continue
            names = {p.name for p in target.iterdir()}
            assert part in names, f"Manifest-Ziel fehlt case-sensitiv: {rel} (Segment {part!r})"
            target = target / part
        return target

    for entry in manifest["icons"]:
        icon = resolve_case_sensitive(entry["src"])
        assert icon.stat().st_size > 0, f"Manifest-Icon ist leer: {icon}"
        with Image.open(icon) as img:
            expected = tuple(int(v) for v in entry["sizes"].split("x"))
            assert img.size == expected, (
                f"Manifest-Groesse stimmt nicht fuer {entry['src']}: "
                f"{img.size} statt {expected}"
            )

    resolve_case_sensitive(manifest["start_url"])
