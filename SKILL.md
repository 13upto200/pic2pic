---
name: pic2pic
description: "Lokaler, datenschutzorientierter Batch-Bildkonverter (Tkinter GUI, Headless-CLI & Python-API) mit Multi-Format-Export (JPG, PNG, GIF, ICO, WEBP, BMP, TIFF, AVIF), Alpha-zu-Weiß-Glättung und Kollisionsschutz (_2, _3)."
version: "0.2.4"
---

# pic2pic — Produkt-Skill (Mensch & LLM)

- **Name:** `pic2pic`
- **Repository:** `https://github.com/13upto200/pic2pic`
- **Version:** `0.2.4` (Stand: `2026-12-08`)
- **Lizenz & Sicherheit:** MIT ([`LICENSE`](LICENSE), Attribution [`NOTICE`](NOTICE), SBOM [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) / [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt)), strikt lokal (**Zero-Egress**), siehe [`SECURITY.md`](SECURITY.md).

## Wann einsetzen — und wann nicht

**Sinnvoller Einsatz:**
- Lokale Stapelkonvertierung von Einzelbildern oder ganzen Ordnerbäumen (`.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.tif`, `.webp`, `.ico`, `.avif`) in ein oder mehrere Zielformate ohne Cloud-Upload.
- Saubere Konvertierung transparenter PNG-/WebP-/ICO-Grafiken nach JPEG oder BMP (automatische Glättung auf weißen Hintergrund) bei striktem Überschreibschutz (`_2`, `_3`).

**Grenzen:**
- Keine verlustbehafteten Größenänderungen, Filter oder Metadaten-Editoren; reiner Formatkonverter.
- Ausgaben werden immer neben der jeweiligen Quelldatei abgelegt (`safe_output_path`).
- AVIF setzt ein Pillow-Build mit AVIF-Codec-Unterstützung voraus.

## Voraussetzungen & Installation

- **Python:** `>= 3.10` (`Pillow>=10.0.0`, optional `tkinterdnd2` für Drag & Drop).
- **Installation:**
  ```bash
  pip install -r requirements.txt
  # oder als Paket mit CLI-Einstiegspunkt `pic2pic`:
  pip install -e .
  ```

## Menschliche Nutzung (Desktop-GUI)

- **Start:** `python pic2pic.py` (ohne Argumente) oder [`START.bat`](START.bat).
- **Bedienung:** Zielformate oben über die Checkboxen wählen, per **Dateien hinzufügen**, **Ordner hinzufügen** oder Drag & Drop laden und mit **Start** konvertieren.

## Maschinelle Aufrufe (Headless-CLI & Python-API)

Im Headless-CLI-Modus öffnet sich **kein** Tkinter-Fenster.

### CLI-Kommandos

```bash
# Version und Hilfe
python pic2pic.py --version
python pic2pic.py --help

# Unterstützte Eingabe- und Ausgabeformate abfragen
python pic2pic.py formats --json

# Einzeldatei in mehrere Zielformate konvertieren
python pic2pic.py convert --file pfad/zum/bild.png --to jpg webp ico --json

# Ganzen Ordner rekursiv konvertieren
python pic2pic.py convert --folder pfad/zum/ordner --to webp png --json
```

### Python-API

```python
from pathlib import Path
from pic2pic import convert_image_to_formats, safe_output_path, iter_image_files_in_folder

ok, fail, errors = convert_image_to_formats(Path("bild.png"), ["jpg", "webp"])
```

## Nebenwirkungen & Exitcodes

- **Dateisystem:** Erzeugt nur konvertierte Dateien im Ordner der Quelldatei (`<stamm>_<format>.<ext>` bzw. `_2`, `_3` bei Kollision). Originale werden niemals verändert oder gelöscht.
- **Symlink-Schutz (CLI):** Symlink-Ziele bei `--file` / `--folder` werden fail-closed abgewiesen (`Exit 1`).
- **Exitcodes:** `0` = alle Ausgaben erfolgreich erzeugt (`converted_outputs > 0`, `failed_outputs == 0`); `1` = fehlende/ungültige Datei bzw. Konvertierungsfehler; `2` = ungültige CLI-Argumente oder unbekanntes Zielformat.

## Weiterführende Dateien

- [`llms.txt`](llms.txt) — Kanonischer KI-/LLM-Kurzindex
- [`llm.txt`](llm.txt) — Kompatibilitätsverweis auf `llms.txt` und `SKILL.md`
- [`README.md`](README.md) · [`README_de.md`](README_de.md) — Zweisprachige Dokumentation
- [`SECURITY.md`](SECURITY.md) — Sicherheits invariantens & Meldeweg
