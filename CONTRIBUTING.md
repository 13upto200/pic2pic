# Contributing to pic2pic / Mitwirken an pic2pic

Welcome! We welcome contributions to `pic2pic` (`13upto200/pic2pic` — Local-first batch image converter desktop application and CLI). To maintain air-gapped process isolation, deterministic collision safety, single-writer filesystem integrity, and compliance across multi-host environments, all contributions must adhere to the quality standards and operational invariants defined below.

[English](#english) · [Deutsch](#deutsch)

---

## English

### 1. General Principles & Quality Gates
1. **Local-First & Zero-Egress (`INV-LOCAL-01`)**: All image ingestion, parsing, conversion, and export execute strictly on localhost without outbound cloud telemetry, analytics, or unsolicited network sockets.
2. **Unprivileged User-Mode Execution (`INV-SEC-02` / `RunAsInvoker`)**: All background worker threads, GUI operations, and CLI invocations execute strictly in unprivileged user space without administrative elevation or root permissions.
3. **Non-Destructive Collision Avoidance (`INV-FS-03`)**: Output filenames are deterministically suffixed (`_2`, `_3`, etc.) using `safe_output_path()` to guarantee that existing user files are never overwritten.
4. **Transparency Normalization (`INV-ALPHA-04`)**: RGBA images converted to formats lacking alpha channel support (e.g., JPEG, BMP) are safely flattened onto a solid white background canvas rather than failing or producing artifacts.
5. **Queue-Isolated Concurrency (`INV-THREAD-05`)**: Batch conversions execute in dedicated background daemon worker threads decoupled from the Tkinter event loop via thread-safe `queue.Queue` IPC.
6. **Bounded Error Trapping (`INV-FAULT-06`)**: Corrupted or unreadable image files are gracefully trapped with explicit status logging without interrupting the active batch conversion queue.
7. **Bounded Memory Management (`INV-MEM-07`)**: Image file descriptors and in-memory buffers are deterministically closed using context managers immediately after format transcoding.
8. **Multi-OS CI Matrix Integrity (`INV-CI-08`)**: All continuous integration checks pass across Windows, Ubuntu, and macOS on Python 3.10–3.13 (`.github/workflows/ci.yml`).
9. **Cloud-Sync & Multi-Agent Defense (`INV-SYNC-09`)**: Hardened `.gitignore` rules preventing multi-host sync conflict artifacts and temporary lock leakage.
10. **48h Security & Governance SLA (`INV-SLA-10`)**: Maintain 48h acknowledgement and 5-business-day triage commitments for security reports per `SECURITY.md` (`support@lukasgeiger.com`).
11. **Version Freeze Discipline (`T-20260920-167562623`)**: Version `0.2.4` is strictly frozen across all manifests and source code. Do not bump the version string. Document all advancements under `## [Unreleased]` in `CHANGELOG.md`.
12. **Clean Code & Regression Testing**: Every feature, enhancement, or bugfix must include regression tests in `tests/`. Keep test coverage at 100% pass rate.

### 2. Local Development Workflow
```bash
# Clone and enter the repository
git clone https://github.com/13upto200/pic2pic.git
cd pic2pic

# Install package with test dependencies
pip install -r requirements-test.txt

# Run comprehensive test suite
PYTHONIOENCODING=utf-8 python -m pytest -ra -v

# Run linter
python -m ruff check .

# Check bytecode compilation
python -m compileall -q .

# Check whitespace and git diff cleanliness
git diff --check

# Verify version freeze discipline (0 version modifications)
git diff -G"version = "
```

### 3. Submission Protocol
- Sign all commits (`git commit --signoff`) confirming the Developer Certificate of Origin (DCO).
- Never commit credentials, tokens, `.env` files, or temporary cache files.
- Ensure all 10 governance invariants (`INV-LOCAL-01` to `INV-SLA-10`) remain VERIFIED.

### 4. Statutory Disclaimer (§ 521 BGB — German Civil Code / Gefälligkeitsrecht)
This software is provided free of charge without commercial compensation. In accordance with § 521 BGB (*Haftung des Schenkers*), liability for any defects in title or material defects is strictly limited to intentional misconduct (*Vorsatz*) and gross negligence (*grobe Fahrlässigkeit*).

---

## Deutsch

### 1. Grundsätze & Qualitäts-Tore
1. **Local-First & Zero-Egress (`INV-LOCAL-01`)**: Sämtliche Lade-, Konvertierungs- und Speicher-Abläufe arbeiten standardmäßig zu 100% offline auf dem lokalen Rechner ohne Telemetrie, Sockets oder externe Datenübertragung.
2. **Unprivilegierte Benutzer-Ausführung (`INV-SEC-02` / `RunAsInvoker`)**: Sämtliche Hintergrund-Worker-Threads, GUI-Abläufe und Aufrufe laufen strikt im unprivilegierten Standard-Benutzerkontext ohne administrative Rechte oder UAC-Elevation.
3. **Nicht-destruktiver Kollisionsschutz (`INV-FS-03`)**: Dateinamen werden bei bestehenden Zieldateien deterministisch mit Suffixen (`_2`, `_3`) versehen (`safe_output_path()`), um ein Überschreiben existierender Dateien auszuschließen.
4. **Transparenz-Normalisierung (`INV-ALPHA-04`)**: RGBA-Bilder werden bei der Konvertierung in deckende Formate (JPEG, BMP) auf einen weißen Hintergrund gerendert, ohne Fehler oder Bildverfälschungen zu erzeugen.
5. **Queue-isolierte Nebenläufigkeit (`INV-THREAD-05`)**: Stapelkonvertierungen laufen in dedizierten Daemon-Worker-Threads und kommunizieren thread-sicher über `queue.Queue` mit der Tkinter-Oberfläche, ohne die GUI zu blockieren.
6. **Isolierte Fehlerbehandlung (`INV-FAULT-06`)**: Beschädigte oder fehlerhafte Bilddateien werden sauber abgefangen und protokolliert, ohne die laufende Stapelverarbeitung zu unterbrechen.
7. **Begrenztes Ressourcenmanagement (`INV-MEM-07`)**: Dateideskriptoren und Bildpuffer werden deterministisch über Kontextmanager unmittelbar nach der Konvertierung freigegeben.
8. **Plattformübergreifende CI-Matrix (`INV-CI-08`)**: Alle automatisierten Tests bestehen verlässlich unter Windows, Ubuntu und macOS auf Python 3.10–3.13 (`.github/workflows/ci.yml`).
9. **Cloud-Sync- & Multi-Host-Sicherheit (`INV-SYNC-09`)**: Gehärtete `.gitignore`-Regeln gegen Konfliktkopien und temporäre Sperrdateien zwischen verschiedenen Rechnern.
10. **48h Sicherheits- & Governance-SLA (`INV-SLA-10`)**: Verbindliche Erstbestätigung binnen 48 Stunden und Triage binnen 5 Werktagen gemäß `SECURITY.md` (`support@lukasgeiger.com`).
11. **Strikte Versions-Freeze-Disziplin (`T-20260920-167562623`)**: Version `0.2.4` bleibt in allen Manifesten und Quelltexten eingefroren. Keine Versionserhöhung vornehmen; alle Änderungen unter `## [Unreleased]` in `CHANGELOG.md` festhalten.
12. **Testabdeckung & Regressionstests**: Für jede Verhaltensänderung ist ein Vertragstest in `tests/` zu ergänzen. Die Testsuite muss zu 100% grün bleiben.

### 2. Lokaler Entwicklungsablauf
```bash
# Repository klonen und öffnen
git clone https://github.com/13upto200/pic2pic.git
cd pic2pic

# Testabhängigkeiten installieren
pip install -r requirements-test.txt

# Vollständige Testsuite ausführen
PYTHONIOENCODING=utf-8 python -m pytest -ra -v

# Linter-Prüfung
python -m ruff check .

# Bytecode-Kompilierung
python -m compileall -q .

# Diff- und Whitespace-Prüfung
git diff --check

# Versions-Freeze prüfen (0 Versions-Modifikationen)
git diff -G"version = "
```

### 3. Einreichung
- Commits per DCO signieren (`git commit --signoff`).
- Keine Zugangsdaten, Passwörter oder temporären Cache-Dateien committen.
- Alle 10 Invarianten (`INV-LOCAL-01` bis `INV-SLA-10`) müssen erfüllt bleiben.

### 4. Gesetzlicher Haftungsausschluss (§ 521 BGB — Gefälligkeitsrecht)
Diese Software wird unentgeltlich bereitgestellt. Gemäß § 521 BGB (*Haftung des Schenkers*) ist die Haftung für Sach- und Rechtsmängel auf Vorsatz und grobe Fahrlässigkeit beschränkt. Die Nutzung erfolgt auf eigene Gefahr.
