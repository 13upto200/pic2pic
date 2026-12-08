"""App-Icon-Loader für pic2pic.

Lädt das Anwendungs-Icon mit robuster Multi-Pfad-Auflösung (PyInstaller-Bundle,
Root-ICOs, assets/ und PNG-Fallbacks) sowohl als PIL-Image (für Bildbearbeitung /
Konvertierungsvorschau) als auch für Tkinter-Fenster mit sicherem Headless-Fallback.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

from PIL import Image


def get_project_root() -> Path:
    """Liefert das Basisverzeichnis für Ressourcen im Repo oder gefrorenen Bundle."""
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


def get_app_icon_path() -> Path | None:
    """Findet den besten verfügbaren Pfad zur Icon-Datei."""
    root = get_project_root()
    candidates = [
        root / "pic2pic.ico",
        root / "USR_pic2pic.ico",
        root / "DesktopIcon.ico",
        root / "icon.ico",
        root / "ICO.ico",
        root / "assets" / "pic2pic.ico",
        root / "assets" / "USR_pic2pic.ico",
        root / "assets" / "DesktopIcon.ico",
        root / "assets" / "icon.ico",
        root / "assets" / "app_icon.ico",
        root / "pic2pic.png",
        root / "USR_pic2pic.png",
        root / "DesktopIcon.png",
        root / "icon.png",
        root / "assets" / "pic2pic.png",
        root / "assets" / "USR_pic2pic.png",
        root / "assets" / "DesktopIcon.png",
        root / "assets" / "icon.png",
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    return None


def load_app_icon_pil(size: int = 64) -> Image.Image:
    """Lädt das Anwendungs-Icon als PIL Image mit resilientem Fallback."""
    from PIL import ImageDraw

    icon_path = get_app_icon_path()
    if icon_path is not None:
        try:
            with Image.open(icon_path) as img:
                return img.convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
        except Exception:
            pass

    # Deterministischer Fallback falls Datei nicht lesbar
    image = Image.new("RGBA", (size, size), (15, 23, 42, 255))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, size - 3, size - 3), radius=max(2, size // 5), outline=(56, 189, 248, 255), width=2)
    draw.ellipse((size * 0.25, size * 0.25, size * 0.75, size * 0.75), outline=(168, 85, 247, 255), width=2)
    return image


def apply_to_tk_window(window: Any) -> bool:
    """Wendet das Anwendungs-Icon auf ein Tkinter-Fenster an (mit sicherem Headless-Fallback)."""
    if os.environ.get("HEADLESS") or os.environ.get("CI_HEADLESS"):
        return False

    icon_path = get_app_icon_path()
    if not icon_path or not icon_path.exists():
        return False

    try:
        if str(icon_path).lower().endswith(".ico") and sys.platform.startswith("win"):
            window.iconbitmap(default=str(icon_path))
            return True
        else:
            from PIL import ImageTk

            pil_img = load_app_icon_pil(size=64)
            photo = ImageTk.PhotoImage(pil_img)
            window.iconphoto(True, photo)
            # Referenz halten gegen Garbage Collection
            setattr(window, "_app_icon_photo", photo)
            return True
    except Exception:
        # Headless- oder Tkinter-Fehler defensiv ignorieren
        return False


def get_app_icon() -> Image.Image:
    """Alias für load_app_icon_pil mit Standardgröße 256."""
    return load_app_icon_pil(size=256)
