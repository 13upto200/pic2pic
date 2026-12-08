# pic2pic – User Guide

Bildkonverter mit Drag & Drop und Mehrfachformat-Unterstützung.

Stand: 2026-08-11

---

## Asset- und Mobile-Scope

Der kanonische Icon-Vertrag ist durch `tests/test_icon_assets.py` und den
aktuellen Lauf mit 5/5 Tests belegt: `assets/favicon.png` ist 32×32 Pixel,
`assets/icon-192.png` 192×192, `assets/icon-512.png` 512×512 und
`assets/apple-touch-icon.png` 180×180.

`mobile_icons/` ist derzeit nur ein Asset-/Manifest-Bestandteil. Das dortige
Manifest verweist auf `./index.html`, aber es gibt keinen Mobile-/Web-
Entry-Point. Eine Mobile-/PWA-Aktivierung, Plattformfreigabe oder Privacy-
Akzeptanz ist daher nicht Teil des aktuellen privaten Windows-Vertrags und
bleibt eine ausdrückliche Maintainerentscheidung.

---

## Was ist pic2pic?

pic2pic konvertiert Bilder zwischen verschiedenen Formaten.
Bilder können per Drag & Drop oder über den Dateiauswahl-Dialog hinzugefügt werden.
Die Konvertierung läuft im Hintergrund, der Status wird live angezeigt.

---

## Installation

### Voraussetzungen

- Python 3.10+ **oder** eine gebaute Windows-EXE (`dist\pic2pic.exe`)
- Windows 10/11 (oder Linux / macOS aus Quellcode)

### Python-Version

```bash
pip install -r requirements.txt
# Testlauf (separate Entwicklungsabhängigkeit)
pip install -r requirements-test.txt
# Optional: Drag-and-Drop
pip install tkinterdnd2
```

Starten:
```bash
python pic2pic.py
```

### EXE-Version

Doppelklick auf `pic2pic.exe` – keine Installation erforderlich. Über `build_exe.bat` bzw. `pic2pic.spec` lässt sich mit PyInstaller jederzeit ein reproduzierbarer Einzeldatei-Build unter `dist\pic2pic.exe` erzeugen.

### Headless-CLI (Skripte & KI-Assistenten)

```bash
python pic2pic.py formats --json
python pic2pic.py convert --file bild.png --to jpg webp --json
python pic2pic.py convert --folder ./bilder --to webp --json
```

---

## Benutzung

### Schritt 1: Bilder hinzufügen

**Option A – Drag & Drop:**
- Bilder direkt aus dem Explorer auf das Programmfenster ziehen

**Option B – Dateiauswahl:**
- Auf **"Dateien hinzufügen"** klicken und Bilder auswählen
- Mehrfachauswahl möglich (Strg+Klick)

**Option C – Ordnerauswahl:**
- Auf **"Ordner hinzufügen"** klicken
- pic2pic durchsucht den Ordner rekursiv nach unterstützten Bilddateien

### Schritt 2: Zielformate wählen

Oben im Bereich **"Zielformate"** ein oder mehrere Ausgabeformate per Checkbox auswählen. Es gibt kein Dropdown-Menü; mehrere Zielformate können gleichzeitig aktiv sein.

### Schritt 3: Konvertierung starten

Klicke auf **"Start"**. Der Status pro Bild wird in der Tabelle angezeigt:

| Symbol | Bedeutung            |
|--------|---------------------|
| ⏳     | In Warteschlange    |
| ✅     | Erfolgreich         |
| ⚠️    | Fehler / Übersprungen|
| —      | Noch nicht gestartet|

Die konvertierten Dateien werden im selben Ordner wie die Originaldateien gespeichert. Der Name folgt dem Muster `base_token.ext`, zum Beispiel `foto.png` → `foto_jpg.jpg`. Falls die Zieldatei schon existiert, hängt pic2pic ein Kollisionssuffix an: `foto_jpg_2.jpg`, `foto_jpg_3.jpg` usw.

---

## Unterstützte Formate

### Eingabe (Quellformate)

`.jpg` `.jpeg` `.png` `.gif` `.bmp` `.tiff` `.tif` `.webp` `.ico` `.avif`

### Ausgabe (Zielformate)

| Format | Beschreibung                              | Besonderheiten                        |
|--------|------------------------------------------|--------------------------------------|
| jpg    | JPEG – komprimiert, für Fotos           | Transparenz wird weiß aufgefüllt     |
| png    | PNG – verlustfrei, mit Transparenz      | Größere Dateien als JPG              |
| webp   | WebP – modernes Format, kompakt         | Sehr gute Kompression                |
| bmp    | BMP – unkomprimiert                     | Große Dateien                        |
| gif    | GIF – für einfache Grafiken             | Max. 256 Farben                      |
| ico    | ICO – Windows-Icon                      | Für App-Icons                        |
| tiff   | TIFF – für professionelle Druckvorstufe | Verlustfrei, sehr große Dateien      |
| avif   | AVIF – modernste Kompression            | Benötigt aktuelles Pillow-Plugin     |

---

## Häufige Fehler

### "Pillow ist nicht installiert"

```bash
pip install pillow
```

### AVIF wird nicht konvertiert

AVIF benötigt Pillow ≥ 9.1.0 mit AVIF-Unterstützung:
```bash
pip install --upgrade pillow
```

Falls AVIF trotzdem nicht funktioniert, ein anderes Format (z. B. WebP) wählen.

### Drag & Drop funktioniert nicht

`tkinterdnd2` ist nicht installiert:
```bash
pip install tkinterdnd2
```
Ohne dieses Paket läuft pic2pic trotzdem – nur ohne Drag & Drop.

### Bild kann nicht gelesen werden

- Datei ist beschädigt oder hat eine falsche Endung
- Sehr alte oder exotische Formate werden nicht unterstützt
- Status zeigt ⚠️ mit Fehlermeldung

---

## FAQ

**F: Wo wird das konvertierte Bild gespeichert?**
A: Im selben Ordner wie das Original, mit Format-Token und neuer Dateiendung.
Beispiel: `C:\Bilder\foto.png` → `C:\Bilder\foto_jpg.jpg`

**F: Wird das Originalbild überschrieben?**
A: Nein. Das Original bleibt erhalten, die konvertierte Datei bekommt eine neue Endung.
Wenn ein Zielname schon existiert, erzeugt pic2pic automatisch den nächsten freien Namen mit `_2`, `_3` usw.

**F: Kann ich mehrere Bilder gleichzeitig konvertieren?**
A: Ja. Alle hinzugefügten Bilder werden beim Klick auf "Start" verarbeitet.

**F: Wird die Bildqualität beim Konvertieren nach JPG reduziert?**
A: Ja. JPG ist ein verlustbehaftetes Format. Der Standard-Qualitätswert ist `90/100` (progressive, optimiert).

**F: Kann ich einen anderen Zielordner wählen?**
A: Nein, pic2pic speichert immer im selben Ordner wie die Quelldatei.
