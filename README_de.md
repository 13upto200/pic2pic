# pic2pic — Lokaler Batch-Bildkonverter

<p align="center">
  <img src="assets/banner.svg" alt="pic2pic Banner" width="100%">
</p>

[English](README.md) · [Deutsch](README_de.md)

[![Version](https://img.shields.io/badge/version-v0.2.4-blue.svg)](pyproject.toml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](pyproject.toml)
[![Tests](https://img.shields.io/badge/pytest-64%20passed-brightgreen.svg)](tests/)
[![Plattform](https://img.shields.io/badge/plattform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)](pyproject.toml)
[![Datenschutz](https://img.shields.io/badge/datenschutz-100%25%20Local--First%20%7C%20Zero--Egress-success.svg)](SECURITY.md)
[![Sicherheit](https://img.shields.io/badge/sicherheit-48h%20SLA-blue.svg)](SECURITY.md)
[![Mitwirken](https://img.shields.io/badge/mitwirken-willkommen-brightgreen.svg)](CONTRIBUTING.md)
[![GUI & CLI](https://img.shields.io/badge/GUI%20%26%20CLI-Tkinter%20%7C%20JSON-informational.svg)](pic2pic.py)
[![Lizenz](https://img.shields.io/badge/Lizenz-MIT-green.svg)](LICENSE)
[![Organisation](https://img.shields.io/badge/13upto200-open--source-blue.svg)](https://github.com/13upto200)
[![LLM Ready](https://img.shields.io/badge/LLM--Ready-SKILL.md%20%7C%20llms.txt-blueviolet.svg)](SKILL.md)

> **Lokale Batch-Bildkonverter-Desktopanwendung und CLI mit parallelem Multi-Format-Export, Alpha-Kanal-Glättung und Kollisionsschutz.**

Maschinenlesbarer Kontext: [`SKILL.md`](SKILL.md) · [`llms.txt`](llms.txt) · [`llm.txt`](llm.txt) · [`SECURITY.md`](SECURITY.md) · [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)

---

## 🧭 Schnellnavigation

- [1. Schnellübersicht](#schnellübersicht)
- [2. Zielgruppen & Auffindbarkeit](#zielgruppen--auffindbarkeit)
- [3. 10-Dimensionen-Vergleichsmatrix](#10-dimensionen-vergleichsmatrix)
- [4. Funktionen](#funktionen)
- [5. Systemarchitektur](#systemarchitektur)
- [6. Konvertierungs-Ablaufdiagramm](#konvertierungs-ablaufdiagramm)
- [7. Kernfähigkeiten & Sicherheitsinvarianten](#kernfähigkeiten--sicherheitsinvarianten)
- [8. Unterstützte Formate](#unterstützte-formate)
- [9. Geschwister-Ökosystem](#geschwister-ökosystem)
- [10. Auffindbarkeit & LLM-Kontext](#auffindbarkeit--llm-kontext)
- [11. Voraussetzungen](#voraussetzungen)
- [12. Installation](#installation)
- [13. Bedienung](#bedienung)
- [14. Executable erstellen](#executable-erstellen)
- [15. Qualitätssicherung](#qualitätssicherung)
- [16. Sicherheitsrichtlinie](#sicherheitsrichtlinie)
- [17. Drittanbieter-Lizenzen & SBOM](#drittanbieter-lizenzen--sbom)
- [18. Lizenz & Haftungsausschluss](#lizenz)

---

<a id="schnellübersicht"></a>
<a id="1-schnellübersicht"></a>
## 1. Schnellübersicht

| Merkmal | Details |
|---|---|
| **App-Name** | `pic2pic` (Repository: `13upto200/pic2pic`) |
| **Aktive Version** | `v0.2.4` |
| **Primärer Zweck** | Lokaler Desktop- & CLI-Batchkonverter für Bilddateien (Windows, Linux, macOS) |
| **Architektur** | Python 3.10+, Tkinter GUI + Headless-CLI (`pic2pic`), Pillow (PIL), Queue-Multithreading |
| **Unterstützte Formate** | Eingabe: 10 Formate; Ausgabe: 9 Formate (paralleler Multi-Export per Checkbox) |
| **Kollisionsschutz** | Deterministische, nicht-destruktive Namensgebung (`_2`, `_3` Suffixe) |
| **Netzwerkverkehr** | Null (100% Local-First, keinerlei Telemetrie, keine Cloud-Abhängigkeiten) |
| **Testabdeckung** | 64 bestandene automatisierte Headless-Vertragstests (1 übersprungen ohne Symlink-Recht, 100% grün) |
| **Mitwirken** | Zweisprachige Richtlinien & 10 Invarianten in [CONTRIBUTING.md](CONTRIBUTING.md) & [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |
| **Lizenz** | MIT-Lizenz |

---

<a id="zielgruppen--auffindbarkeit"></a>
<a id="2-zielgruppen--auffindbarkeit"></a>
## 2. Zielgruppen & Auffindbarkeit

`pic2pic` ist für datenschutzbewusste Power-User, professionelle Designer, Compliance-Verantwortliche und autonome KI-Agenten konzipiert:

| Persona ID | Zielgruppe / Persona | Gelöstes Kernproblem | Primärer Arbeitsablauf & Absicht |
|:---:|---|---|---|
| **[PERSONA-01]** | **Desktop Power-User & Büroangestellte** | Konvertierung großer Mengen von Scans, Belegen und Fotos ohne Cloud-Wartezeiten oder Upload-Größenbeschränkungen. | Ordner mit hunderten `.heic` / `.png` / `.tiff` Dateien einlesen; standardisierte `.jpg` oder `.png` direkt neben den Eingangsdateien ohne Überschreibgefahr ablegen. |
| **[PERSONA-02]** | **Web-Designer & Asset-Pipeline-Entwickler** | Zeitgleiche Generierung moderner Webformate (WebP, ICO, AVIF) in unterschiedlichen Auflösungen aus einem einzelnen Masterbild. | Checkboxen für Multi-Export anhaken (`WEBP` + `PNG` + `ICO`); produktionsreife Webgrafiken und Favicons in einem einzigen Durchlauf erzeugen. |
| **[PERSONA-03]** | **Datenschutzbewusste Organisationen & Air-Gapped-Umgebungen** | Strikte Compliance-Auflagen (DSGVO, Berufsgeheimnis, HIPAA), die das Hochladen von Dokumenten oder Plänen zu Cloud-Diensten verbieten. | 100% isolierte Offline-Verarbeitung ohne Sockets, ohne Telemetrie und im unprivilegierten Standardbenutzer-Modus (`RunAsInvoker`). |
| **[PERSONA-04]** | **Autonome KI-Agenten & Skript-Pipelines** | Verlässliche, deterministische Bildstapelverarbeitung per CLI / Headless-Aufruf mit strukturierten Rückgabewerten. | Skriptbare Python-API und Standalone-EXE; deterministische Suffixe (`_2`, `_3`) verhindern Race Conditions im Dateisystem. |

### High-Intent Suchbegriffe & Auffindbarkeits-Schlagwörter
- **Deutsch:** `lokaler Bildkonverter offline`, `Bilder im Batch konvertieren ohne Cloud`, `Transparenz weißer Hintergrund JPG Konverter`, `Bilderstapelverarbeitung Python Desktop`, `Kollisionsschutz ohne Überschreiben Bildkonvertierung`
- **English:** `offline batch image converter`, `local-first png to webp converter`, `zero egress image format transcoder`, `batch convert transparent png to jpg white background`, `python pillow bulk image converter desktop`, `collision safe batch image export`

---

<a id="10-dimensionen-vergleichsmatrix"></a>
<a id="3-10-dimensionen-vergleichsmatrix"></a>
## 3. 10-Dimensionen-Vergleichsmatrix

Die folgende Matrix vergleicht `pic2pic` mit bestehenden Konvertierungslösungen entlang von 10 architektonischen und betrieblichen Dimensionen:

| Dimension / Invariante | `pic2pic` (`13upto200`) | Cloud SaaS Konverter (CloudConvert, iLoveIMG) | Schwere Desktop-Suiten (Photoshop, GIMP) | CLI-Kommandozeilen (ImageMagick, ffmpeg) | Generische Ad-Hoc Python-Skripte |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Zero-Egress Datenschutz (INV-LOCAL-01)** | :white_check_mark: **100% Lokal / 0 Sockets** | :x: Upload auf fremde Server | :warning: Cloud-Sync / Telemetrie | :white_check_mark: Lokale Ausführung | :warning: Ungeprüfte Netzwerkaufrufe |
| **2. Unprivilegierte Ausführung (INV-SEC-02)** | :white_check_mark: **RunAsInvoker Benutzermodus** | :white_check_mark: Browser-Sandbox | :warning: Admin-Installation/Dienste nötig | :warning: Systemweite PATH-Binaries | :white_check_mark: Benutzerskript |
| **3. Paralleler Multi-Format-Export** | :white_check_mark: **Parallele Checkbox-Wahl** | :warning: Meist nur 1 Format pro Lauf | :x: Sequenzieller manueller Export | :warning: Komplexe CLI-Argumentketten | :x: Erfordert manuelle Schleifen |
| **4. Kollisionsschutz (INV-FS-03)** | :white_check_mark: **Deterministisch `_2`, `_3`** | :x: Überschreiben oder ZIP-Archiv | :warning: Warndialog / Überschreiben | :x: Standardmäßig stilles Überschreiben | :x: Hohes Überschreibrisiko |
| **5. Alpha-auf-Weiß Glättung (INV-ALPHA-04)** | :white_check_mark: **Automatische Normalisierung** | :warning: Oft schwarze Hintergrundblöcke | :white_check_mark: Manuelle Ebenenreduktion | :warning: Erfordert `-flatten` Flag | :x: Schwarze Artefakt-Kästen standardmäßig |
| **6. Queue-isoliertes UI (INV-THREAD-05)** | :white_check_mark: **Reaktionsschneller FIFO-Worker** | :white_check_mark: Asynchroner Serverjob | :warning: Hoher RAM-Bedarf / UI-Ruckeln | :x: Nur CLI (keine grafische GUI) | :x: Blockiert Haupt-Thread |
| **7. Datei-isolierte Fehlererholung (INV-FAULT-06)** | :white_check_mark: **Granulares Fehler-Ledger** | :warning: Abbruch bei fehlerhafter Datei | :warning: Manueller Dialog pro Datei | :x: Non-Zero Exit bricht Skript ab | :x: Unbehandelte Exceptions stoppen Lauf |
| **8. Geringer Fußabdruck (INV-MEM-07)** | :white_check_mark: **Leichtgewichtig / Standalone EXE** | :white_check_mark: Reine Web-Nutzung | :x: Gigabyte-Schwergewichte | :warning: Komplexe Binärabhängigkeiten | :warning: Python-Umgebung erforderlich |
| **9. Multi-Host-Lock-Disziplin (INV-SYNC-09)** | :white_check_mark: **Kanonische Lock-Disziplin** | :x: Zentraler Cloud-Lock-in | :x: Proprietäre Cloud-Locks | :x: Unkenntnis von Cloud-Locks | :x: Synchronisationskonflikte |
| **10. Sicherheits-SLA & Haftung (INV-SLA-10)** | :white_check_mark: **48h SLA / § 521 BGB** | :x: Standard-AGBs | :warning: Nur bei Enterprise-Verträgen | :warning: Community Best-Effort | :x: Keine formale Richtlinie |

---

<a id="funktionen"></a>
<a id="4-funktionen"></a>
## 4. Funktionen

- **Paralleler Multi-Format-Export:** Wählen Sie mehrere Zielformate gleichzeitig über Checkboxen aus (JPG, JPEG, PNG, GIF, ICO, WEBP, BMP, TIFF, AVIF).
- **Flexible Batch-Eingabe:** Fügen Sie einzelne Dateien, ganze Ordner (inklusive rekursiver Unterordner-Suche) oder Dateien per Drag-and-Drop (über optionales `tkinterdnd2`) hinzu.
- **Intelligente Transparenz-Glättung:** Transparente Pixel in RGBA-Quelldateien werden beim Export in Formate ohne Alpha-Unterstützung (z. B. JPEG, BMP) sauber auf einen weißen Hintergrund gerendert.
- **Nicht-destruktiver Kollisionsschutz:** Vorhandene Dateien werden niemals überschrieben. Ist der Zielname bereits vergeben, wird automatisch ein Zähler angehängt (`foto_jpg_2.jpg`, `foto_jpg_3.jpg`).
- **Reaktionsschnelles Threading:** Bilddekodierung und -enkodierung laufen in einem separaten Hintergrund-Worker-Thread; die Benutzeroberfläche bleibt jederzeit flüssig bedienbar.
- **Echtzeit-Statusübersicht:** Live-Fortschrittsanzeige in einer tabellarischen Baumansicht mit klaren Statusindikatoren (`Warteschlange`, `Erfolg`, `Warnung`, `Fehler`).
- **Autark & Konfigurationsfrei:** Startet direkt mit Standard-Python und Pillow, ohne externe Datenbanken, Hintergrunddienste oder Benutzerkonten.

---

<a id="systemarchitektur"></a>
<a id="5-systemarchitektur"></a>
## 5. Systemarchitektur

Das folgende Diagramm visualisiert den Aufbau der Anwendung über GUI-, Nebenläufigkeits-, Verarbeitungs- und Speicherschichten:

```mermaid
graph TD
    subgraph UI["Desktop-Benutzeroberfläche (Tkinter)"]
        A["Datei-/Ordner-Auswahl & Drag-and-Drop"] --> B["Format-Auswahl (Checkboxen)"]
        B --> C["Steuerung & Kontrollleiste"]
        C --> D["Treeview-Statustabelle"]
    end

    subgraph Threading["Nebenläufigkeits- & Warteschlangenschicht"]
        C -->|"Start-Signal"| E["Worker-Manager"]
        E -->|"Dateien einreihen"| F["Warteschlange (queue.Queue)"]
        F -->|"Aufgaben abarbeiten"| G["Hintergrund-Worker-Thread"]
        G -->|"Statusmeldungen (FIFO)"| D
    end

    subgraph Engine["Pillow-Bildverarbeitungskern"]
        G --> H["Laden & Formaterkennung"]
        H --> I{"Alpha-Kanal vorhanden?"}
        I -->|"Ja & Ziel ohne Alpha"| J["Alpha-Normalisierer (Auf Weiß glätten)"]
        I -->|"Nein oder Ziel mit Alpha"| K["Direkte Farbdurchleitung"]
        J --> L["Format-Encoder (JPEG, PNG, WEBP, ICO, AVIF)"]
        K --> L
    end

    subgraph Storage["Nicht-destruktive Speicherschicht"]
        L --> M["Kollisionsschutz (safe_output_path)"]
        M --> N{"Zieldatei existiert?"}
        N -->|"Nein"| O["Schreibe base_token.ext"]
        N -->|"Ja"| P["Zähler inkrementieren (base_token_2.ext, base_token_3.ext)"]
        P --> O
    end
```

---

<a id="konvertierungs-ablaufdiagramm"></a>
<a id="6-konvertierungs-ablaufdiagramm"></a>
## 6. Konvertierungs-Ablaufdiagramm

Das folgende Sequenzdiagramm veranschaulicht den vollständigen Ablauf von der Benutzerinteraktion bis zum Schreiben auf die Festplatte:

```mermaid
sequenceDiagram
    autonumber
    actor User as Benutzer / Operator
    participant UI as Tkinter GUI (pic2pic.py)
    participant Worker as Hintergrund-Worker-Thread
    participant Normalizer as Bildnormalisierer / Pillow
    participant Collision as Kollisionsschutz (safe_output_path)
    participant FS as Lokales Dateisystem

    User->>UI: Bilddateien oder Ordner auswählen
    User->>UI: Gewünschte Zielformate anhaken (z. B. JPG, PNG, WEBP)
    User->>UI: Klick auf 'Start'
    UI->>UI: Steuerelemente sperren & Tabelle initialisieren
    UI->>Worker: Worker-Thread starten
    loop Für jede Eingabedatei
        Worker->>FS: Bilddatei öffnen
        Worker->>Normalizer: Farbmodus & Abmessungen prüfen
        alt Zielformat unterstützt kein Alpha (z. B. JPEG/BMP)
            Normalizer->>Normalizer: Weiße RGB-Leinwand anlegen & Transparenz einblenden
        end
        loop Für jedes ausgewählte Zielformat
            Worker->>Collision: Zielpfad berechnen
            Collision->>FS: Existenz prüfen
            opt Dateikollision erkannt
                Collision->>Collision: Inkrementierten Suffix erzeugen (_2, _3)
            end
            Collision-->>Worker: Kollisionsfreien Zielpfad zurückgeben
            Worker->>FS: Konvertiertes Bild schreiben
            Worker->>UI: Fortschritt über Queue melden
            UI->>UI: Zeilenstatus aktualisieren (Erfolg / Warnung)
        end
    end
    Worker->>UI: Abschluss-Signal senden
    UI->>UI: Steuerelemente freigeben & Fertigstellung melden
```

---

<a id="kernfähigkeiten--sicherheitsinvarianten"></a>
<a id="governance--und-laufzeit-invarianten"></a>
<a id="7-kernfähigkeiten--sicherheitsinvarianten"></a>
## 7. Kernfähigkeiten & Sicherheitsinvarianten

Die Anwendung setzt zehn architektonische und betriebliche Garantien für Datenintegrität, Vorhersehbarkeit und kompromisslose lokale Sicherheit durch:

| Invarianten-ID | Bezeichnung | Implementierungsmechanismus | Fail-Closed-Garantie |
|:---:|---|---|---|
| **INV-LOCAL-01** | Null Datenausleitung & 100% Offline | Reine Offline-Python-Standardbibliothek und Pillow-Dekoder | Keinerlei Telemetrie, keine externen Netzwerk-Sockets, keine Cloud-Ausleitung. |
| **INV-SEC-02** | Unprivilegierter Benutzerbetrieb (RunAsInvoker) | Standard-Desktopausführung im Benutzerbereich ohne UAC-Elevation | Läuft strikt mit Standard-Benutzerrechten; Administratorrechte sind untersagt. |
| **INV-FS-03** | Deterministischer Kollisionsschutz | Reine Funktion `safe_output_path()` mit numerischen Zählersuffixen | Vorhandene Zieldateien werden niemals überschrieben; Ausgaben erhalten `_2`, `_3`. |
| **INV-ALPHA-04** | Transparenz-Normalisierung | Pillow RGBA-zu-RGB Glättung auf weißem Hintergrund | Verhindert schwarze Blockartefakte beim Export transparenter Bilder nach JPEG/BMP. |
| **INV-THREAD-05** | Queue-isolierte Thread-Nebenläufigkeit | Hintergrund-Daemon-Thread mit nachrichtenbasierter `queue.Queue` | Haupt-GUI-Thread bleibt jederzeit reaktionsfähig; Statusaktualisierung erfolgt via FIFO. |
| **INV-FAULT-06** | Datei-isolierte Fehlerbehandlung & Recovery | Granulares Try/Except pro Einzelbild mit detailliertem Status | Eine beschädigte oder unlesbare Datei bricht die nachfolgende Konvertierung nicht ab. |
| **INV-MEM-07** | Ressourcen- und Speicherbegrenzung | Deterministisches Kontext-Management für Pillow-Dateideskriptoren | Dateihandles und Bildpuffer werden unmittelbar nach jedem Export freigegeben. |
| **INV-CI-08** | Plattformübergreifende Multi-OS-CI-Matrix | GitHub Actions `.github/workflows/ci.yml` für Windows, Ubuntu und macOS | Erzwingt fehlerfreie Testläufe, Linting und Kompilierung unter Python 3.10–3.13. |
| **INV-SYNC-09** | Multi-Agenten-Lock-Disziplin & Sync-Schutz | Gehärtete `.gitignore` und strikte Beachtung von kanonischem `LOCK-SYSTEM.md` | Verhindert Race Conditions und OneDrive-Dateikonflikte zwischen beiden Systemen. |
| **INV-SLA-10** | 48h Sicherheitsreaktions- & 5-Tage-Triage-SLA | Koordinierte Offenlegung via GitHub Advisories und Sicherheits-Postfach | Sicherheitsanfragen werden binnen 48h beantwortet; Triage erfolgt in 5 Werktagen. |

---

<a id="unterstützte-formate"></a>
<a id="8-unterstützte-formate"></a>
## 8. Unterstützte Formate

| Format | Dateiendung | Eingabe | Ausgabe | Besonderheiten |
|---|---|:---:|:---:|---|
| **JPEG** | `.jpg`, `.jpeg` | :white_check_mark: | :white_check_mark: | RGBA wird automatisch auf weißen Grund geglättet |
| **PNG** | `.png` | :white_check_mark: | :white_check_mark: | Vollständige Unterstützung von Transparenz und Alphakanälen |
| **WebP** | `.webp` | :white_check_mark: | :white_check_mark: | Verlustfreie und verlustbehaftete WebP-Kompression |
| **GIF** | `.gif` | :white_check_mark: | :white_check_mark: | Paletten-basierte Konvertierung |
| **ICO** | `.ico` | :white_check_mark: | :white_check_mark: | Windows-Icon-Container mit mehreren Auflösungen |
| **BMP** | `.bmp` | :white_check_mark: | :white_check_mark: | Windows-Bitmap; Alpha wird sauber auf Weiß gerechnet |
| **TIFF** | `.tiff`, `.tif` | :white_check_mark: | :white_check_mark: | Unkomprimiertes / getaggtes Bilddateiformat |
| **AVIF** | `.avif` | :white_check_mark: | :white_check_mark: | Verfügbar, sofern vom installierten Pillow-Build unterstützt |

---

<a id="geschwister-ökosystem"></a>
<a id="9-geschwister-ökosystem"></a>
## 9. Geschwister-Ökosystem

`pic2pic` ist Teil des offenen Desktop-Ökosystems **`13upto200`**:

| Projekt | Organisation | Schwerpunkt | Repository |
|---|---|---|---|
| **PDFtoPDFocr** | `13upto200` | Lokale Texterkennung (OCR) und Erstellung durchsuchbarer PDFs | [13upto200/PDFtoPDFocr](https://github.com/13upto200/PDFtoPDFocr) |
| **UniversalInvoiceMail** | `13upto200` | Automatisierte Rechnungsextraktion und lokale E-Mail-Archivierung | [13upto200/UniversalInvoiceMail](https://github.com/13upto200/UniversalInvoiceMail) |
| **UniversalMailCleaner** | `13upto200` | Datenschutzorientierter Postfach-Bereiniger & Newsletter-Abmelder | [13upto200/UniversalMailCleaner](https://github.com/13upto200/UniversalMailCleaner) |
| **MailProcessor** | `13upto200` | Windows-Tray-Launcher und IMAP-Postfach-Manager | [13upto200/MailProcessor](https://github.com/13upto200/MailProcessor) |
| **CleanMarkdown** | `13upto200` | Lokale Markdown-Bereinigung, Tabellenformatierung & Dokumentations-Linter | [13upto200/CleanMarkdown](https://github.com/13upto200/CleanMarkdown) |
| **LitZen** | `13upto200` | Akademischer Literaturverwalter und BibTeX-Zitations-Workspace | [13upto200/LitZen](https://github.com/13upto200/LitZen) |
| **DokuZen** | `13upto200` | Lokale Dokumentationsindizierung und Wissensverwaltung | [13upto200/DokuZen](https://github.com/13upto200/DokuZen) |
| **FavExtract** | `13upto200` | Lokaler Browser-Lesezeichen-Exporter & `.url`-Ordner-Roundtrip-Werkzeug | [13upto200/FavExtract](https://github.com/13upto200/FavExtract) |
| **RSS-BOOKSTORE** | `13upto200` | Chromium-RSS/Atom-Lesezeichen-Erweiterung mit Windows-`.url`-Sync | [13upto200/RSS-BOOKSTORE](https://github.com/13upto200/RSS-BOOKSTORE) |
| **SoftwareCenter** | `13upto200` | Desktop-Verknüpfungsmanager, Anwendungsstarter und App-Katalog | [13upto200/SoftwareCenter](https://github.com/13upto200/SoftwareCenter) |
| **CloudLockFixer** | `13upto200` | Diagnosewerkzeug zur Behebung von Cloud-Synchronisationssperren | [13upto200/CloudLockFixer](https://github.com/13upto200/CloudLockFixer) |
| **KnowledgeDigest** | `13upto200` | Lokaler Markdown-Dokumentationscompiler und Wissensaggregator | [13upto200/KnowledgeDigest](https://github.com/13upto200/KnowledgeDigest) |
| **ExplorerPro** | `13upto200` | Erweiterte Dateiverwaltung und räumliche Datei-Organisation | [13upto200/ExplorerPro](https://github.com/13upto200/ExplorerPro) |
| **ProFiler** | `13upto200` | Stapel-Metadateninspektion, Sortierung und Dateikategorisierung | [13upto200/ProFiler](https://github.com/13upto200/ProFiler) |
| **DevCenter** | `13upto200` | Entwickler-Arbeitsplatz mit Projektverwaltung und Taskboards | [13upto200/DevCenter](https://github.com/13upto200/DevCenter) |
| **safe-start-for-codex** | `13upto200` | Sichere Start- und Isolationsumgebung für autonome KI-Agenten | [13upto200/safe-start-for-codex](https://github.com/13upto200/safe-start-for-codex) |
| **filecommander-mcp** | `open201miles` | Model Context Protocol lokale Dateisystem-Brücke | [open201miles/filecommander-mcp](https://github.com/open201miles/filecommander-mcp) |
| **13upto200** | `13upto200` | Organisationsprofil und Katalog datenschutzorientierter Desktop-Apps | [13upto200](https://github.com/13upto200) |

---

<a id="auffindbarkeit--llm-kontext"></a>
<a id="10-auffindbarkeit--llm-kontext"></a>
## 10. Auffindbarkeit & LLM-Kontext

Für automatisierte Agenten, Code-Assistenten und Sprachmodelle:
- Produkt-Skill & CLI-Vertrag: [`SKILL.md`](SKILL.md)
- Maschinenlesbare Übersicht: [`llms.txt`](llms.txt) (Kompatibilitätsverweis: [`llm.txt`](llm.txt))
- Sicherheitsrichtlinie & Invarianten: [`SECURITY.md`](SECURITY.md)
- Verhaltenskodex: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
- Maschinenlesbares QA-Receipt: [`QA_FUNCTIONAL.json`](QA_FUNCTIONAL.json)
- Drittanbieter-Lizenzinventar & SBOM: [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) / [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt)

---

<a id="voraussetzungen"></a>
<a id="11-voraussetzungen"></a>
## 11. Voraussetzungen

- **Betriebssystem:** Windows 10 / 11 (oder kompatible Desktop-Umgebung)
- **Python:** Version `3.10`, `3.11`, `3.12` oder `3.13`
- **Kernbibliothek:** `Pillow>=10.0.0`
- **Optionale Bibliothek:** `tkinterdnd2` (für Drag-and-Drop)

---

<a id="installation"></a>
<a id="12-installation"></a>
## 12. Installation

```powershell
# Repository klonen
git clone https://github.com/13upto200/pic2pic.git
cd pic2pic

# Laufzeitabhängigkeiten installieren
pip install -r requirements.txt

# Oder als editierbares Paket inklusive CLI-Einstiegspunkt (`pic2pic`)
pip install -e .

# (Optional) Drag-and-Drop-Unterstützung aktivieren
pip install tkinterdnd2
```

### Mit deinem LLM installieren

Kopiere diesen Prompt in deinen KI-Programmierassistenten (siehe [`llms.txt`](llms.txt) und [`SKILL.md`](SKILL.md) für maschinenlesbare Vorgaben):

```text
Klone https://github.com/13upto200/pic2pic.git, installiere die Laufzeitabhängigkeiten über `pip install -r requirements.txt` (sowie optional `pip install -e .` und `-r requirements-test.txt`), lies `SKILL.md` und `llms.txt` und prüfe die Installation lokal mit `python pic2pic.py --version`, `python pic2pic.py formats --json` sowie `python -m pytest -q`.
```

---

<a id="bedienung"></a>
<a id="13-bedienung"></a>
## 13. Bedienung

Starten Sie die grafische Anwendung oder nutzen Sie die Headless-CLI:

```powershell
# Desktop-GUI starten
python pic2pic.py

# Headless-CLI (für Skripte & KI-Assistenten)
python pic2pic.py formats --json
python pic2pic.py convert --file foto.png --to jpg webp ico --json
python pic2pic.py convert --folder ./bilder --to webp --json
```

Oder nutzen Sie die mitgelieferte Batch-Datei:

```cmd
START.bat
```

### Desktop-UI-Aufbau & Ablauf

```text
+---------------------------------------------------------------------------------------+
|  pic2pic – Batch-Bildkonverter (Local-First Desktop)                         [-][o][x]|
+---------------------------------------------------------------------------------------+
|  +-- Zielformate ----------+  [📁 Dateien hinzufügen] [📂 Ordner hinzufügen] [▶ Start]|
|  | [X] JPG     [ ] WEBP    |  [🧹 Refresh]           [🗑️ Markierte löschen]          |
|  | [ ] JPEG    [ ] BMP     |                                                          |
|  | [X] PNG     [ ] TIFF    |                                                          |
|  | [ ] GIF     [ ] AVIF    |                                                          |
|  | [X] ICO                 |                                                          |
|  +-------------------------+                                                          |
|                                                                                       |
|  +-- Drag & Drop Ablagebereich ----------------------------------------------------+  |
|  |          📥 Dateien oder Ordner hier ablegen oder die Buttons oben nutzen       |  |
|  +---------------------------------------------------------------------------------+  |
|                                                                                       |
|  +-- Batch-Warteschlange & Live-Status-Tabelle (Treeview) -------------------------+  |
|  | Datei              | Ordner                      | Status | Ergebnis            |  |
|  |--------------------+-----------------------------+--------+---------------------|  |
|  | banner_master.png  | C:\Projekte\Marke\Assets    |   ✅   | 3 erstellt          |  |
|  | screenshot_raw.bmp | C:\Projekte\Doku\Screens    |   ✅   | 1 erstellt          |  |
|  | scan_seite01.tiff  | D:\Scans\Belege_2026        |   ⏳   | Konvertiere...      |  |
|  +---------------------------------------------------------------------------------+  |
|  Gesamt: 3 Dateien | Aktive Ziele: JPG, PNG, ICO | Egress: 0 Sockets (Offline)        |
+---------------------------------------------------------------------------------------+
```

1. Zielformate oben über die Checkboxen markieren.
2. Über **Dateien hinzufügen** oder **Ordner hinzufügen** Bilder auswählen.
3. Auf **Start** klicken.
4. Den Fortschritt in der Tabelle verfolgen. Die Ausgabedateien liegen direkt neben den jeweiligen Originaldateien.

---

<a id="executable-erstellen"></a>
<a id="14-executable-erstellen"></a>
## 14. Executable erstellen

Um eine eigenständige Windows-`.exe` zu generieren:

```cmd
build_exe.bat
```

Das Skript nutzt PyInstaller und [`pic2pic.spec`](pic2pic.spec), um eine gebündelte `dist\pic2pic.exe` mit integriertem Anwendungssymbol zu bauen.

---

<a id="qualitätssicherung"></a>
<a id="15-qualitätssicherung"></a>
## 15. Qualitätssicherung

Das Repository verfügt über eine vollständige, 100% headless lauffähige Testsuite:

```powershell
# Test-Abhängigkeiten installieren
pip install -r requirements-test.txt

# Vollständige Pytest-Suite ausführen
python -m pytest -q

# Funktions-QA mit maschinenlesbarem Receipt ausführen
python scripts/run_functional_qa.py
```

- **Funktions-QA (`tests/test_functional_qa.py`):** Prüft Kollisionsschutz, Formatmatrix, Transparenzglättung, Worker-Zustände und Fehlerpfade.
- **Icon-QA (`tests/test_icon_assets.py`):** Validiert Dateipfade, Bildauflösungen und das PWA-Manifest.
- **Abhängigkeitsvertrag (`tests/test_dependency_contract.py`):** Stellt sicher, dass Testpakete nicht in den Laufzeitabhängigkeiten liegen.
- **Metadaten- & Hygiene-Vertrag (`tests/test_metadata.py`):** Prüft CI-Workflow-Struktur und Multi-OS-Matrix (`.github/workflows/ci.yml`), gehärtete `.gitignore`-Muster, zweisprachige README-Parität, Mermaid-Syntax, Shields-Badges, PEP 621 Metadaten und UTF-8-Encoding.
- **GitHub Actions CI-Matrix (`.github/workflows/ci.yml`):** Multi-OS-Matrix über Windows, Ubuntu und macOS auf Python 3.10–3.13 mit Pip-Caching, Ruff-Linting, Bytecode-Kompilierung und Pytest-Testsuite.

---

<a id="sicherheitsrichtlinie"></a>
<a id="16-sicherheitsrichtlinie"></a>
## 16. Sicherheitsrichtlinie

Sicherheitsupdates, garantierte Reaktionszeiten (SLA) und Kontaktwege sind in der [SECURITY.md](SECURITY.md) hinterlegt. Alle sicherheitsrelevanten Anfragen werden innerhalb von **48 Stunden** beantwortet.

---

<a id="drittanbieter-lizenzen--sbom"></a>
<a id="drittanbieter-lizenzen"></a>
<a id="17-drittanbieter-lizenzen--sbom"></a>
## 17. Drittanbieter-Lizenzen & Level 1 SBOM

`pic2pic` stützt sich ausschließlich auf zulässige, auditierte Open-Source-Bibliotheken und Komponenten der Python-Standardbibliothek. Die projektweite Attribuierung ist in der kanonischen [NOTICE](NOTICE)-Datei hinterlegt. Vollständige Lizenzbedingungen, Copyright-Erklärungen und die architektonische Level-1-SBOM-Invariantenmatrix sind in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) und der Begleitdatei [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt) dokumentiert.

---

<a id="lizenz"></a>
<a id="lizenz--haftungsausschluss"></a>
<a id="18-lizenz--haftungsausschluss"></a>
## 18. Lizenz & Gesetzlicher Haftungsausschluss (§ 521 BGB)

Dieses Projekt ist unter den Bedingungen der **MIT-Lizenz** lizenziert. Weitere Informationen finden Sie in der [LICENSE](LICENSE)-Datei.
Die Attribuierung ist in [NOTICE](NOTICE) verankert. Richtlinien für Beiträge und Entwicklungsinvarianten sind in [CONTRIBUTING.md](CONTRIBUTING.md) dokumentiert. Informationen zu Drittanbieter-Lizenzen und Hinweisen finden Sie in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) und [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).

> ### ⚖️ Gesetzlicher Haftungsausschluss (§ 521 BGB — Gefälligkeitsrecht)
> Diese Software wird unentgeltlich und ohne kommerzielles Entgelt zur Verfügung gestellt. Gemäß § 521 BGB beschränkt sich die Haftung des Bereitstellers für Sach- und Rechtsmängel auf Vorsatz und grobe Fahrlässigkeit. Die Nutzung der Software erfolgt auf eigene Verantwortung. Für unvorhergesehene Datenverluste, Konvertierungsabweichungen oder Dateisystemmodifikationen wird über den gesetzlichen Rahmen hinaus keine Haftung übernommen.

