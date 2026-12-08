# Changelog - pic2pic

Alle wesentlichen Änderungen an **pic2pic** (`13upto200/pic2pic`, MIT License) werden in dieser Datei dokumentiert. Das Format orientiert sich an Keep a Changelog.

## [Unreleased] - 2026-12-08

### Added
- **Headless-CLI & P-022 Einstiege (`pic2pic.py`, `SKILL.md`, `llm.txt`, `pyproject.toml`)**: Neue Headless-CLI (`--version`, `--help`, `formats --json`, `convert --file/--folder --to ... --json`) sowie Konsoleneinstieg `pic2pic` bei unverändertem Tkinter-GUI-Start ohne Argumente.
- **Open-Source-Community & Installationsblock (`CODE_OF_CONDUCT.md`, `README.md`, `README_de.md`)**: Zweisprachigen Contributor Covenant (`CODE_OF_CONDUCT.md`), Abschnitt *Install with your LLM / Mit deinem LLM installieren* sowie das visuelle Desktop-UI-Schema in Section 13 ergänzt.
- **Vertragstests (`tests/test_cli_and_p022.py`)**: Neue Subprozess-, Format-, Multi-Export-, Kollisions-, Symlink-Schutz- und P-022/Hygiene-Vertragstests ergänzt.

### Changed
- **Open-Source-Veröffentlichung (`13upto200/pic2pic`, MIT)**: Repository-Metadaten, `SECURITY.md`, `CONTRIBUTING.md`, `NOTICE`, `THIRD_PARTY_LICENSES.md/.txt`, `assets/banner.svg`, `llms.txt`, `build_exe.bat` und Ökosystem-Verlinkungen vollständig auf `13upto200/pic2pic` umgestellt, lokale Entwicklerpfade sowie interne Steuerdateien entfernt und PEP-639-Lizenzangabe (`license = "MIT"` ohne widersprechenden `License ::`-Classifier) repariert.

## [0.2.4] - 2026-09-20

### Added / Hardened
- Vollständige Asset-, Icon-, PWA- und Store-Suite (`1024x1024` Master-PNGs, 7-Layer Windows-ICOs, `app_icon_loader.py`, `mobile_icons/`, `store_assets/`).
- Zweisprachige Richtlinien (`CONTRIBUTING.md`), 10 Governance- und Laufzeitinvarianten (`INV-LOCAL-01` bis `INV-SLA-10`), `NOTICE`, Level-1-SBOM (`THIRD_PARTY_LICENSES.md` / `THIRD_PARTY_LICENSES.txt`) und Multi-OS CI-Matrix (Windows, Ubuntu, macOS, Python 3.10–3.13).
- Automatisierte Tests (`tests/test_functional_qa.py`, `tests/test_assets_and_icons.py`, `tests/test_icon_assets.py`, `tests/test_dependency_contract.py`, `tests/test_metadata.py`) und maschinenlesbares QA-Receipt (`QA_FUNCTIONAL.json`).

## [0.2.3] - 2026-09-12

### Added
- Responsives SVG-Header-Banner (`assets/banner.svg`) sowie zweisprachige README-Struktur mit 18-Punkte-Schnellnavigation und Mermaid-Architekturdiagrammen.

## [0.2.0] - 2026-09-07

### Added
- Headless-Funktions-QA für Kollisionsschutz (`safe_output_path`), Alpha-zu-Weiß-Glättung (JPEG/BMP), Formatmatrix (JPG, JPEG, PNG, GIF, ICO, WEBP, BMP, TIFF, AVIF) und Worker-Status-Queue.
- Zweisprachige Sicherheitsrichtlinie (`SECURITY.md`) mit Zero-Egress- und RunAsInvoker-Invarianten sowie MIT-Lizenz (`LICENSE`).
