#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

import argparse
import json
import os
import sys
import threading
import queue
from pathlib import Path

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# Optional: Drag & Drop via tkinterdnd2 (falls installiert)
try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
    HAS_DND = True
except ImportError:
    HAS_DND = False
    DND_FILES = None
    TkinterDnD = None

# Bildverarbeitung
try:
    from PIL import Image, UnidentifiedImageError
except ImportError:
    raise SystemExit(
        "Pillow ist nicht installiert. Bitte mit `pip install pillow` nachinstallieren."
    )

try:
    from app_icon_loader import apply_to_tk_window, get_app_icon_path as _loader_icon_path
except ImportError:
    apply_to_tk_window = None
    _loader_icon_path = None

APP_TITLE = "Bildkonverter – Drag & Drop, Mehrfachformate, Status"
__version__ = "0.2.4"

# Erweiterbare Zielformate (Schlüssel = kurze Kennung für Suffix)
# pil_format = Pillow-Formatstring; ext = Zieldateiendung
FORMATS = {
    "jpg":  {"pil_format": "JPEG", "ext": ".jpg"},
    "jpeg": {"pil_format": "JPEG", "ext": ".jpeg"},
    "png":  {"pil_format": "PNG",  "ext": ".png"},
    "gif":  {"pil_format": "GIF",  "ext": ".gif"},
    "ico":  {"pil_format": "ICO",  "ext": ".ico"},
    "webp": {"pil_format": "WEBP", "ext": ".webp"},
    "bmp":  {"pil_format": "BMP",  "ext": ".bmp"},
    "tiff": {"pil_format": "TIFF", "ext": ".tiff"},
    # AVIF setzt Pillow/Plugin-Unterstützung voraus; wird automatisch versucht
    "avif": {"pil_format": "AVIF", "ext": ".avif"},
}

# Dateiendungen, die als Eingabe akzeptiert werden (erweiterbar)
ACCEPTED_INPUT_EXTS = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
    ".webp", ".ico", ".avif",
}

# Statussymbole
STATUS_NONE = "—"
STATUS_PENDING = "⏳"
STATUS_OK = "✅"
STATUS_WARN = "⚠️"

def split_dnd_files(dnd_data: str):
    """
    Zerlegt die von TkDND gelieferten Pfadstrings in einzelne Pfade.
    Handhabt geschweifte Klammern (Windows) und Leerzeichen korrekt.
    """
    if not dnd_data:
        return []
    out = []
    token = ""
    in_brace = False
    for ch in dnd_data:
        if ch == "{":
            if token:
                out.append(token)
                token = ""
            in_brace = True
        elif ch == "}":
            in_brace = False
            if token:
                out.append(token)
                token = ""
        elif ch in (" ", "\t", "\n", "\r"):
            if in_brace:
                token += ch
            else:
                if token:
                    out.append(token)
                    token = ""
        else:
            token += ch
    if token:
        out.append(token)
    return out

def is_image_file(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in ACCEPTED_INPUT_EXTS

def iter_image_files_in_folder(folder: Path):
    for root, _, files in os.walk(folder):
        for name in files:
            p = Path(root) / name
            if is_image_file(p):
                yield p

def safe_output_path(folder: Path, base: str, token: str, ext: str) -> Path:
    """
    Erzeugt einen Ausgabepfad wie base_token.ext, ohne bestehende Dateien zu überschreiben.
    Bei Kollision wird _2, _3, ... angehängt.
    """
    candidate = folder / f"{base}_{token}{ext}"
    if not candidate.exists():
        return candidate
    i = 2
    while True:
        candidate_i = folder / f"{base}_{token}_{i}{ext}"
        if not candidate_i.exists():
            return candidate_i
        i += 1

def has_alpha(img: Image.Image) -> bool:
    """Prüft, ob ein Pillow-Bild einen Transparenz-/Alphakanal besitzt."""
    if img.mode in ("RGBA", "LA", "PA", "RGBa", "La"):
        return True
    bands = img.getbands()
    if "A" in bands or "a" in bands:
        return True
    return img.mode == "P" and "transparency" in img.info


def _flatten_alpha_to_white(img: Image.Image) -> Image.Image:
    """Glättet ein Bild mit Transparenz auf einem reinweißen RGB-Hintergrund."""
    img_rgba = img.convert("RGBA")
    rgb_bg = Image.new("RGB", img_rgba.size, (255, 255, 255))
    rgb_bg.paste(img_rgba, mask=img_rgba.split()[3])
    return rgb_bg


def convert_image_to_formats(src_path: Path, targets: list[str]) -> tuple[int, int, list[str]]:
    """
    Konvertiert ein Bild in mehrere Zielformate.
    Gibt zurück: (anzahl_ok, anzahl_fail, fehlerliste)
    """
    if not targets:
        return 0, 0, []

    ok = 0
    fail = 0
    errors = []

    try:
        im = Image.open(src_path)
    except UnidentifiedImageError as e:
        return 0, len(targets), [f"Nicht lesbar: {e}"]
    except OSError as e:
        return 0, len(targets), [f"Öffnen fehlgeschlagen: {e}"]

    try:
        for token in targets:
            token_norm = token.lower()
            spec = FORMATS.get(token_norm)
            if not spec:
                fail += 1
                errors.append(f"Unbekanntes Zielformat: {token}")
                continue

            pil_format = spec["pil_format"]
            ext = spec["ext"]

            # Pillow kann manche Formate nur speichern, wenn das Bild passend konvertiert wurde
            img_for_save = im
            try:
                # Für GIF: Palette ist meist sinnvoll
                if pil_format == "GIF":
                    if img_for_save.mode not in ("P", "L"):
                        img_for_save = img_for_save.convert("P", palette=Image.ADAPTIVE)

                # Für JPEG und BMP: keine Transparenz erlaubt -> auf Weiß glätten
                elif pil_format in ("JPEG", "BMP"):
                    if has_alpha(img_for_save):
                        img_for_save = _flatten_alpha_to_white(img_for_save)
                    elif img_for_save.mode != "RGB":
                        img_for_save = img_for_save.convert("RGB")

                # Für ICO: bevorzugt "RGBA" oder "RGB"
                elif pil_format == "ICO":
                    if img_for_save.mode not in ("RGBA", "RGB"):
                        img_for_save = img_for_save.convert("RGBA" if has_alpha(img_for_save) else "RGB")

                else:
                    # Generisch: PNG/WEBP/TIFF/AVIF etc. unterstützen RGBA direkt
                    pass

                out_path = safe_output_path(src_path.parent, src_path.stem, token_norm, ext)

                save_kwargs = {}
                if pil_format == "JPEG":
                    # Qualität moderat hoch, progressive
                    save_kwargs.update({"quality": 90, "progressive": True, "optimize": True})
                if pil_format == "WEBP":
                    save_kwargs.update({"quality": 90, "method": 6})
                if pil_format == "ICO":
                    # Standardgrößen; kann weggelassen werden – hier beispielhaft
                    # save_kwargs.update({"sizes": [(16, 16), (32, 32), (48, 48), (64, 64)]})
                    pass

                img_for_save.save(out_path, format=pil_format, **save_kwargs)
                ok += 1

            except Exception as e:
                fail += 1
                errors.append(f"{token}: {e}")
    finally:
        try:
            im.close()
        except Exception:
            pass

    return ok, fail, errors


class ImageConverterApp(TkinterDnD.Tk if HAS_DND else tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("980x640")
        self.minsize(860, 520)

        # Datenhaltung
        self.items = {}  # tree_id -> dict(item)
        self.process_thread = None
        self.process_running = False
        self.ui_queue = queue.Queue()

        # Zielformate (Checkbox-Variablen)
        self.format_vars = {key: tk.BooleanVar(value=False) for key in FORMATS.keys()}

        self._set_app_icon()
        self._build_ui()
        self._poll_ui_queue()

    def _set_app_icon(self):
        if apply_to_tk_window is not None and apply_to_tk_window(self):
            return
        icon_path = self._get_app_icon_path()
        if icon_path and icon_path.exists():
            try:
                if str(icon_path).endswith('.ico'):
                    self.iconbitmap(default=str(icon_path))
                else:
                    icon_img = tk.PhotoImage(file=str(icon_path))
                    self.iconphoto(True, icon_img)
            except Exception:
                pass

    @staticmethod
    def _get_app_icon_path() -> Path | None:
        if _loader_icon_path is not None:
            path = _loader_icon_path()
            if path is not None:
                return path
        base = Path(__file__).parent
        candidates = [
            base / "pic2pic.ico",
            base / "icon.ico",
            base / "assets" / "icon.ico",
            base / "pic2pic.png",
            base / "icon.png",
            base / "assets" / "icon.png",
        ]
        for c in candidates:
            if c.exists():
                return c
        return None

    def _build_ui(self):
        self.style = ttk.Style(self)
        if "vista" in self.style.theme_names():
            self.style.theme_use("vista")

        # Obere Leiste: Format-Checkboxen + Buttons
        top = ttk.Frame(self, padding=(10, 10, 10, 0))
        top.pack(side=tk.TOP, fill=tk.X)

        formats_frame = ttk.Labelframe(top, text="Zielformate", padding=10)
        formats_frame.pack(side=tk.LEFT, anchor="nw", padx=(0, 10))

        # Checkboxen in 2 Spalten
        fmt_keys = list(FORMATS.keys())
        half = (len(fmt_keys) + 1) // 2
        col1 = fmt_keys[:half]
        col2 = fmt_keys[half:]

        col_frame_1 = ttk.Frame(formats_frame)
        col_frame_1.pack(side=tk.LEFT, padx=(0, 12))
        col_frame_2 = ttk.Frame(formats_frame)
        col_frame_2.pack(side=tk.LEFT)

        for key in col1:
            ttk.Checkbutton(col_frame_1, text=key.upper(), variable=self.format_vars[key]).pack(anchor="w")
        for key in col2:
            ttk.Checkbutton(col_frame_2, text=key.upper(), variable=self.format_vars[key]).pack(anchor="w")

        buttons_frame = ttk.Frame(top)
        buttons_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.btn_add_files = ttk.Button(buttons_frame, text="Dateien hinzufügen", command=self.on_add_files)
        self.btn_add_dir = ttk.Button(buttons_frame, text="Ordner hinzufügen", command=self.on_add_dir)
        self.btn_start = ttk.Button(buttons_frame, text="Start", command=self.on_start)
        self.btn_clear_all = ttk.Button(buttons_frame, text="🧹 refresh", command=self.on_refresh)
        self.btn_delete_sel = ttk.Button(buttons_frame, text="🗑️ Markierte löschen", command=self.on_delete_selected)

        self.btn_add_files.grid(row=0, column=0, padx=(0, 8), pady=(0, 6), sticky="w")
        self.btn_add_dir.grid(row=0, column=1, padx=(0, 8), pady=(0, 6), sticky="w")
        self.btn_start.grid(row=0, column=2, padx=(0, 8), pady=(0, 6), sticky="w")
        self.btn_clear_all.grid(row=0, column=3, padx=(0, 8), pady=(0, 6), sticky="w")
        self.btn_delete_sel.grid(row=0, column=4, padx=(0, 8), pady=(0, 6), sticky="w")

        # Drag & Drop Bereich
        dnd_frame = ttk.Frame(self, padding=10)
        dnd_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.drop_area = tk.Label(
            dnd_frame,
            text="Ziehe Dateien/Ordner hierher (Drag & Drop)\noder nutze die Buttons oben.",
            relief=tk.RIDGE,
            borderwidth=2,
            height=4,
            anchor="center",
            bg="#f7f7f7"
        )
        self.drop_area.pack(side=tk.TOP, fill=tk.X, pady=(0, 8))

        if HAS_DND:
            self.drop_area.drop_target_register(DND_FILES)
            self.drop_area.dnd_bind("<<Drop>>", self.on_drop)
        else:
            self.drop_area.configure(
                text="Ziehe Dateien/Ordner hierher (Drag & Drop)\n"
                     "Hinweis: Für echtes Drag & Drop bitte `tkinterdnd2` installieren.\n"
                     "Alternativ nutze die Buttons oben."
            )

        # Treeview für Liste
        tree_frame = ttk.Frame(dnd_frame)
        tree_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        columns = ("name", "ordner", "status", "info")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="extended")
        self.tree.heading("name", text="Datei")
        self.tree.heading("ordner", text="Ordner")
        self.tree.heading("status", text="Status")
        self.tree.heading("info", text="Ergebnis")

        self.tree.column("name", width=260, anchor="w")
        self.tree.column("ordner", width=380, anchor="w")
        self.tree.column("status", width=70, anchor="center")
        self.tree.column("info", width=220, anchor="w")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=vsb.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)

        # Abschluss-Hinweis
        self.done_label = tk.Label(
            self,
            text="Konvertierung abgeschlossen!",
            fg="#0a8f08",
            font=("Segoe UI", 11, "bold")
        )
        self.done_label.pack(side=tk.BOTTOM, pady=8)
        self.done_label.pack_forget()  # initial unsichtbar

        # Event: Bei Veränderungen die Abschlussmeldung ausblenden
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.hide_done())
        self.bind_all("<Any-KeyPress>", lambda e: self.hide_done())
        self.bind_all("<Button-1>", lambda e: self.hide_done())

    # --------------------------
    # UI Aktionen
    # --------------------------

    def on_drop(self, event):
        self.hide_done()
        paths = split_dnd_files(event.data)
        to_add = []
        for p in paths:
            pth = Path(p)
            if pth.is_dir():
                to_add.extend(iter_image_files_in_folder(pth))
            elif is_image_file(pth):
                to_add.append(pth)
        self._add_paths(to_add)

    def on_add_files(self):
        self.hide_done()
        filetypes = [
            ("Bilder", " ".join(f"*{ext}" for ext in sorted(ACCEPTED_INPUT_EXTS))),
            ("Alle Dateien", "*.*"),
        ]
        selection = filedialog.askopenfilenames(title="Bilder auswählen", filetypes=filetypes)
        if not selection:
            return
        paths = [Path(s) for s in selection if is_image_file(Path(s))]
        self._add_paths(paths)

    def on_add_dir(self):
        self.hide_done()
        dirname = filedialog.askdirectory(title="Ordner auswählen")
        if not dirname:
            return
        folder = Path(dirname)
        paths = list(iter_image_files_in_folder(folder))
        self._add_paths(paths)

    def on_start(self):
        self.hide_done()
        if self.process_running:
            return
        targets = [k for k, var in self.format_vars.items() if var.get()]
        if not targets:
            messagebox.showinfo("Hinweis", "Bitte wähle mindestens ein Zielformat aus.")
            return

        # Prüfen, ob es Items gibt, die noch nicht verarbeitet wurden
        pending_items = [it for it in self.items.values() if not it["processed"]]
        if not pending_items:
            messagebox.showinfo("Hinweis", "Keine unerledigten Einträge in der Liste.")
            return

        # UI sperren
        self._set_controls_enabled(False)

        # Start Worker-Thread
        self.process_running = True
        self.process_thread = threading.Thread(target=self._worker_process, args=(targets,), daemon=True)
        self.process_thread.start()

    def on_refresh(self):
        self.hide_done()
        if self.process_running:
            messagebox.showwarning("Läuft noch", "Bitte warte bis die Konvertierung abgeschlossen ist.")
            return
        # Alles löschen
        for iid in list(self.items.keys()):
            self.tree.delete(iid)
        self.items.clear()

    def on_delete_selected(self):
        self.hide_done()
        if self.process_running:
            messagebox.showwarning("Läuft noch", "Während der Konvertierung können keine Einträge gelöscht werden.")
            return
        sel = self.tree.selection()
        for iid in sel:
            if iid in self.items:
                del self.items[iid]
            self.tree.delete(iid)

    # --------------------------
    # Interne Helfer
    # --------------------------

    def _add_paths(self, paths):
        """
        Fügt Pfade hinzu. Duplikate werden vermieden,
        außer es gibt den Pfad nur als 'bereits verarbeitet' – dann darf neu hinzugefügt werden.
        """
        count_added = 0
        existing_by_path = {}
        for iid, it in self.items.items():
            existing_by_path.setdefault(it["path"], []).append(it)

        for p in paths:
            p = p.resolve()
            existing = existing_by_path.get(str(p), [])
            already_present_unprocessed = any(not it["processed"] for it in existing)
            if already_present_unprocessed:
                # Überspringe Duplikat, das noch ansteht
                continue
            # Hinzufügen erlaubt (entweder neu oder bereits verarbeitet vorhanden)
            iid = self.tree.insert(
                "", tk.END,
                values=(p.name, str(p.parent), STATUS_NONE, ""),
            )
            item = {
                "path": str(p),
                "processed": False,
                "status": STATUS_NONE,
                "info": "",
            }
            self.items[iid] = item
            existing_by_path.setdefault(str(p), []).append(item)
            count_added += 1

        # Wenn count_added == 0 und paths nicht leer: alles bereits als anstehend vorhanden

    def _set_controls_enabled(self, enabled: bool):
        state = ("!disabled" if enabled else "disabled")
        for btn in (self.btn_add_files, self.btn_add_dir, self.btn_start, self.btn_clear_all, self.btn_delete_sel):
            btn.state([state])

    def hide_done(self):
        if self.done_label.winfo_ismapped():
            self.done_label.pack_forget()

    def show_done(self):
        # Nur anzeigen, wenn wirklich alles abgearbeitet ist
        any_unprocessed = any(not it["processed"] for it in self.items.values())
        if not any_unprocessed:
            self.done_label.pack(side=tk.BOTTOM, pady=8)

    def _worker_process(self, targets: list[str]):
        """
        Arbeitet alle nicht verarbeiteten Einträge ab und sendet UI-Updates über ui_queue.
        """
        for iid, it in list(self.items.items()):
            if it["processed"]:
                continue

            # Status auf PENDING
            self.ui_queue.put(("update_status", iid, STATUS_PENDING, ""))

            src = Path(it["path"])
            ok, fail, errs = convert_image_to_formats(src, targets)

            if fail == 0 and ok > 0:
                final_status = STATUS_OK
                info = f"{ok} erstellt"
            elif ok == 0 and fail > 0:
                final_status = STATUS_WARN
                info = "Fehler: " + "; ".join(errs[:2]) + (" ..." if len(errs) > 2 else "")
            else:
                final_status = STATUS_WARN
                info = f"{ok} ok / {fail} Fehler"

            # Update UI
            self.ui_queue.put(("update_status", iid, final_status, info))
            self.ui_queue.put(("mark_processed", iid))

        # Fertig
        self.ui_queue.put(("processing_done", None))

    def _poll_ui_queue(self):
        try:
            while True:
                msg = self.ui_queue.get_nowait()
                self._handle_ui_message(msg)
        except queue.Empty:
            pass
        finally:
            self.after(50, self._poll_ui_queue)

    def _handle_ui_message(self, msg):
        kind = msg[0]
        if kind == "update_status":
            _, iid, status, info = msg
            if iid in self.items:
                self.items[iid]["status"] = status
                self.items[iid]["info"] = info
                vals = list(self.tree.item(iid, "values"))
                # name, ordner, status, info
                vals[2] = status
                vals[3] = info
                self.tree.item(iid, values=tuple(vals))
        elif kind == "mark_processed":
            _, iid = msg
            if iid in self.items:
                self.items[iid]["processed"] = True
        elif kind == "processing_done":
            self.process_running = False
            self.process_thread = None
            self._set_controls_enabled(True)
            self.show_done()


def _ensure_utf8_cli_streams() -> None:
    """Konfiguriert UTF-8-Ausgabe im CLI-Modus defensiv ohne Streams zu sprengen."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def build_cli_parser() -> argparse.ArgumentParser:
    """Erstellt den Headless-CLI-Parser für Mensch- und LLM-Automatisierung."""
    parser = argparse.ArgumentParser(
        prog="pic2pic",
        description="pic2pic — Local-First Batch-Bildkonverter (Tkinter GUI & Headless-CLI).",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"pic2pic {__version__}",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    fmt_parser = subparsers.add_parser(
        "formats",
        help="Unterstützte Eingabe- und Zielformate anzeigen",
    )
    fmt_parser.add_argument("--json", action="store_true", help="Strukturierte JSON-Ausgabe")

    conv_parser = subparsers.add_parser(
        "convert",
        help="Einzelbild oder Ordner im Headless-Modus konvertieren (kollisionsfrei)",
    )
    src_group = conv_parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--file", help="Pfad zu einer einzelnen Bilddatei")
    src_group.add_argument("--folder", help="Pfad zu einem Ordner (rekursiv)")
    conv_parser.add_argument(
        "--to",
        nargs="+",
        required=True,
        type=str.lower,
        choices=tuple(FORMATS.keys()),
        help="Ein oder mehrere Zielformate (z. B. jpg png webp)",
    )
    conv_parser.add_argument("--json", action="store_true", help="Strukturierte JSON-Ausgabe")
    return parser


def _emit_cli_payload(payload: dict, as_json: bool, lines: list[str], is_error: bool = False) -> None:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False))
        return
    stream = sys.stderr if is_error else sys.stdout
    for line in lines:
        print(line, file=stream)


def run_cli(argv: list[str]) -> int:
    """Führt die Headless-CLI ohne GUI-Initialisierung aus."""
    _ensure_utf8_cli_streams()
    parser = build_cli_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2

    if args.command == "formats":
        payload = {
            "ok": True,
            "version": __version__,
            "command": "formats",
            "input_extensions": sorted(ACCEPTED_INPUT_EXTS),
            "output_formats": [
                {"token": tok, "pil_format": spec["pil_format"], "extension": spec["ext"]}
                for tok, spec in FORMATS.items()
            ],
        }
        lines = [
            f"Eingabeformate ({len(ACCEPTED_INPUT_EXTS)}): {', '.join(sorted(ACCEPTED_INPUT_EXTS))}",
            f"Zielformate ({len(FORMATS)}): {', '.join(FORMATS.keys())}",
        ]
        _emit_cli_payload(payload, args.json, lines)
        return 0

    targets = list(dict.fromkeys(args.to))
    sources: list[Path] = []
    if args.file:
        src = Path(args.file.strip().strip('"'))
        if src.is_symlink() or not src.is_file():
            msg = f"Bilddatei nicht gefunden oder ungültiger Pfad: {src}"
            _emit_cli_payload({"ok": False, "version": __version__, "command": "convert", "error": msg}, args.json, [f"Fehler: {msg}"], is_error=True)
            return 1
        if not is_image_file(src):
            msg = f"Nicht unterstütztes Eingabeformat: {src.name}"
            _emit_cli_payload({"ok": False, "version": __version__, "command": "convert", "error": msg}, args.json, [f"Fehler: {msg}"], is_error=True)
            return 1
        sources = [src]
    else:
        folder = Path(args.folder.strip().strip('"'))
        if folder.is_symlink() or not folder.is_dir():
            msg = f"Ordner nicht gefunden oder ungültiger Pfad: {folder}"
            _emit_cli_payload({"ok": False, "version": __version__, "command": "convert", "error": msg}, args.json, [f"Fehler: {msg}"], is_error=True)
            return 1
        sources = sorted(p for p in iter_image_files_in_folder(folder) if not p.is_symlink())
        if not sources:
            msg = f"Keine unterstützten Bilddateien in Ordner gefunden: {folder}"
            _emit_cli_payload({"ok": False, "version": __version__, "command": "convert", "total_files": 0, "error": msg}, args.json, [msg], is_error=True)
            return 1

    results = []
    total_ok = 0
    total_fail = 0
    for src in sources:
        ok, fail, errors = convert_image_to_formats(src, targets)
        total_ok += ok
        total_fail += fail
        results.append({"file": str(src), "ok": ok, "fail": fail, "errors": errors})

    all_ok = total_fail == 0 and total_ok > 0
    payload = {
        "ok": all_ok,
        "version": __version__,
        "command": "convert",
        "targets": targets,
        "total_files": len(sources),
        "converted_outputs": total_ok,
        "failed_outputs": total_fail,
        "results": results,
    }
    lines = [f"Abgeschlossen: {total_ok} Ausgabe(n) erstellt, {total_fail} Fehler ({len(sources)} Quelldatei(en))."]
    _emit_cli_payload(payload, args.json, lines, is_error=not all_ok)
    return 0 if all_ok else 1


def main(argv=None):
    args_list = list(sys.argv[1:] if argv is None else argv)
    if args_list:
        return run_cli(args_list)

    app = ImageConverterApp()
    # Zentrieren
    app.update_idletasks()
    w = app.winfo_width()
    h = app.winfo_height()
    sw = app.winfo_screenwidth()
    sh = app.winfo_screenheight()
    x = (sw // 2) - (w // 2)
    y = (sh // 2) - (h // 2)
    app.geometry(f"{w}x{h}+{x}+{y}")
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
