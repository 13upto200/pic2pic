# pic2pic — Local-First Batch Image Converter

<p align="center">
  <img src="assets/banner.svg" alt="pic2pic Banner" width="100%">
</p>

[English](README.md) · [Deutsch](README_de.md)

[![Version](https://img.shields.io/badge/version-v0.2.4-blue.svg)](pyproject.toml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](pyproject.toml)
[![Tests](https://img.shields.io/badge/pytest-64%20passed-brightgreen.svg)](tests/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)](pyproject.toml)
[![Privacy](https://img.shields.io/badge/privacy-100%25%20Local--First%20%7C%20Zero--Egress-success.svg)](SECURITY.md)
[![Security](https://img.shields.io/badge/security-48h%20SLA-blue.svg)](SECURITY.md)
[![Contributing](https://img.shields.io/badge/contributing-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![GUI](https://img.shields.io/badge/GUI%20%26%20CLI-Tkinter%20%7C%20JSON-informational.svg)](pic2pic.py)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Organization](https://img.shields.io/badge/13upto200-open--source-blue.svg)](https://github.com/13upto200)
[![LLM Ready](https://img.shields.io/badge/LLM--Ready-SKILL.md%20%7C%20llms.txt-blueviolet.svg)](SKILL.md)

> **Local-first batch image converter desktop application and CLI with multi-format export, alpha channel handling, and collision avoidance.**

Machine-readable context: [`SKILL.md`](SKILL.md) · [`llms.txt`](llms.txt) · [`llm.txt`](llm.txt) · [`SECURITY.md`](SECURITY.md) · [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)

---

## 🧭 Quick Navigation

- [1. Quick Reference](#quick-reference)
- [2. Target Personas & Discoverability](#target-personas--discoverability)
- [3. 10-Dimension Comparative Matrix](#10-dimension-comparative-matrix)
- [4. Features](#features)
- [5. System Architecture](#system-architecture)
- [6. Conversion Sequence Flow](#conversion-sequence-flow)
- [7. Core Capabilities & Safety Invariants](#core-capabilities--safety-invariants)
- [8. Supported Formats](#supported-formats)
- [9. Sibling Ecosystem](#sibling-ecosystem)
- [10. Discovery Context](#discovery-context)
- [11. Prerequisites](#prerequisites)
- [12. Installation](#installation)
- [13. Usage](#usage)
- [14. Build Executable](#build-executable)
- [15. Quality Assurance](#quality-assurance)
- [16. Security Policy](#security-policy)
- [17. Third-Party Licenses & SBOM](#third-party-licenses--sbom)
- [18. License & Statutory Disclaimer](#license)

---

<a id="quick-reference"></a>
<a id="1-quick-reference"></a>
## 1. Quick Reference

| Attribute | Details |
|---|---|
| **App Name** | `pic2pic` (Repository: `13upto200/pic2pic`) |
| **Active Version** | `v0.2.4` |
| **Primary Scope** | Local-first desktop & CLI batch image converter (Windows, Linux, macOS) |
| **Architecture** | Python 3.10+, Tkinter GUI + Headless CLI (`pic2pic`), Pillow (PIL), Queue Threading |
| **Supported Formats** | Ingestion: 10 formats; Output: 9 formats (concurrent multi-export) |
| **Collision Protection** | Deterministic non-destructive naming (`_2`, `_3` suffixing) |
| **Network Egress** | Zero (100% Local-First, no telemetry, no cloud dependencies) |
| **Test Coverage** | 64 passed headless automated contract tests (1 skipped on non-admin OS symlink privilege, 100% green) |
| **Contributing** | Bilingual guidelines & 10 invariants in [CONTRIBUTING.md](CONTRIBUTING.md) & [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |
| **License** | MIT License |

---

<a id="target-personas--discoverability"></a>
<a id="2-target-personas--discoverability"></a>
## 2. Target Personas & Discoverability

`pic2pic` is designed for privacy-centric power users, professional designers, compliance officers, and automated AI coding agents:

| Persona ID | Target Persona | Core Challenge Solved | Primary Workflow & Intent |
|:---:|---|---|---|
| **[PERSONA-01]** | **Desktop Power Users & Office Professionals** | High-volume batch conversion of scans, receipts, and camera photos without cloud upload delays or file size limits. | Ingest folders with hundreds of `.heic` / `.png` / `.tiff` files; export standardized `.jpg` or `.png` directly adjacent to inputs with zero overwriting. |
| **[PERSONA-02]** | **Web Designers & Asset Pipeline Engineers** | Generating multi-resolution, modern web assets (WebP, ICO, AVIF) simultaneously from single high-resolution master images. | Check multi-export checkboxes (`WEBP` + `PNG` + `ICO`); generate production-ready web graphics and multi-resolution favicons in a single pass. |
| **[PERSONA-03]** | **Privacy-Conscious Organizations & Air-Gapped Operators** | Strict regulatory requirements (GDPR, HIPAA, SOC 2) prohibiting transmission of confidential medical, legal, or blueprint graphics to cloud APIs. | 100% air-gapped conversion with zero socket initialization, zero telemetry, and non-elevated user mode (`RunAsInvoker`). |
| **[PERSONA-04]** | **Autonomous AI Agents & Scripting Workflows** | Reliable, predictable CLI / headless batch image processing with deterministic collision prevention and structured exit codes. | Scriptable Python API and standalone executable packaging; deterministic `_2`, `_3` suffixing eliminates race conditions. |

### High-Intent Search Queries & Discovery Keywords
- **English:** `offline batch image converter`, `local-first png to webp converter`, `zero egress image format transcoder`, `batch convert transparent png to jpg white background`, `python pillow bulk image converter desktop`, `collision safe batch image export`
- **Deutsch:** `lokaler Bildkonverter offline`, `Bilder im Batch konvertieren ohne Cloud`, `Transparenz weißer Hintergrund JPG Konverter`, `Bilderstapelverarbeitung Python Desktop`, `Kollisionsschutz ohne Überschreiben Bildkonvertierung`

---

<a id="10-dimension-comparative-matrix"></a>
<a id="3-10-dimension-comparative-matrix"></a>
<a id="comparative-matrix"></a>
## 3. 10-Dimension Comparative Matrix

The following matrix contrasts `pic2pic` against prevailing image conversion solutions across 10 architectural and operational dimensions:

| Dimension / Invariant | `pic2pic` (`13upto200`) | Cloud SaaS Converters (CloudConvert, iLoveIMG) | Heavy Desktop Suites (Photoshop, GIMP) | CLI Command-Line (ImageMagick, ffmpeg) | Generic Ad-Hoc Python Scripts |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Zero-Egress Privacy (INV-LOCAL-01)** | :white_check_mark: **100% Local / 0 Sockets** | :x: Uploads to remote servers | :warning: Cloud sync / telemetry | :white_check_mark: Local execution | :warning: Unaudited network calls |
| **2. Non-Elevated Execution (INV-SEC-02)** | :white_check_mark: **RunAsInvoker User-Mode** | :white_check_mark: Browser sandbox | :warning: Needs admin install/services | :warning: System binary PATH install | :white_check_mark: User script |
| **3. Concurrent Multi-Format Export** | :white_check_mark: **Parallel Multi-Select** | :warning: Often single format per run | :x: Sequential manual export | :warning: Complex chained CLI args | :x: Requires manual scripting |
| **4. Collision Avoidance (INV-FS-03)** | :white_check_mark: **Deterministic `_2`, `_3`** | :x: Overwrites or zip bundle | :warning: Prompt dialog / overwrite | :x: Default silent overwrite | :x: Unhandled overwrite risk |
| **5. Alpha-to-White Blending (INV-ALPHA-04)** | :white_check_mark: **Automatic Canvas Normalization** | :warning: Inconsistent black blocks | :white_check_mark: Manual layer flattened | :warning: Requires custom `-flatten` flag | :x: Black box artifact default |
| **6. Queue-Isolated UI (INV-THREAD-05)** | :white_check_mark: **Responsive FIFO Worker** | :white_check_mark: Remote async job | :warning: High RAM / sluggish batch | :x: Headless CLI only (no GUI) | :x: Blocks console / UI thread |
| **7. Per-File Fault Isolation (INV-FAULT-06)** | :white_check_mark: **Bounded Recovery Ledger** | :warning: Batch halts on corruption | :warning: Manual error modal per file | :x: Non-zero exit code halts batch | :x: Unhandled tracebacks halt run |
| **8. Zero-Install Footprint (INV-MEM-07)** | :white_check_mark: **Lightweight / Standalone EXE** | :white_check_mark: Browser-based | :x: Heavy multi-gigabyte footprint | :warning: Complex binary dependencies | :warning: Pip environment needed |
| **9. Multi-Host Lock Defense (INV-SYNC-09)** | :white_check_mark: **Canonical Lock Disziplin** | :x: Central server lock-in | :x: Proprietary cloud lockers | :x: Unaware of cloud-sync locks | :x: Sync collision prone |
| **10. Security SLA & Disclosure (INV-SLA-10)** | :white_check_mark: **48h SLA / § 521 BGB** | :x: Standard Terms of Service | :warning: Enterprise tier SLA only | :warning: Community best-effort | :x: No formal SLA / policy |

---

<a id="features"></a>
<a id="4-features"></a>
## 4. Features

- **Concurrent Multi-Format Export:** Select multiple target formats at once via checkboxes (JPG, JPEG, PNG, GIF, ICO, WEBP, BMP, TIFF, AVIF).
- **Flexible Batch Input:** Add individual files, complete folders (traversed recursively), or drop files directly onto the UI via optional `tkinterdnd2`.
- **Intelligent Alpha Handling:** Transparent pixels in RGBA sources are cleanly blended onto a solid white background when saving to formats without alpha support (e.g. JPEG, BMP).
- **Non-Destructive Collision Avoidance:** Existing files are never overwritten. A deterministic numerical counter (`foto_jpg_2.jpg`, `foto_jpg_3.jpg`) is appended if the destination filename is already taken.
- **Responsive Threaded Processing:** Image decoding and encoding runs in an isolated background thread with thread-safe queue updates, keeping the UI interactive.
- **Real-Time Status Ledger:** Live per-file conversion progress with status indicators (`Queued`, `Success`, `Warning`, `Error`).
- **Zero Configuration & Self-Contained:** Runs immediately with standard Python and Pillow, without requiring database setup, daemon processes, or cloud accounts.

---

<a id="system-architecture"></a>
<a id="5-system-architecture"></a>
## 5. System Architecture

The following diagram illustrates the component architecture and data flow across UI, concurrency, image processing, and filesystem layers:

```mermaid
graph TD
    subgraph UI["Desktop User Interface (Tkinter)"]
        A["File/Folder Picker & Drag-and-Drop"] --> B["Format Selection Checkboxes"]
        B --> C["Conversion Control Panel"]
        C --> D["Treeview Status Ledger"]
    end

    subgraph Threading["Concurrency & Queue Layer"]
        C -->|"Start Signal"| E["Thread Worker Manager"]
        E -->|"Enqueue Files"| F["Worker Queue (queue.Queue)"]
        F -->|"Task Processing"| G["Background Conversion Thread"]
        G -->|"Status Updates (Queued)"| D
    end

    subgraph Engine["Pillow Image Processing Core"]
        G --> H["Image Ingestion & Format Detector"]
        H --> I{"Alpha Channel Detected?"}
        I -->|"Yes & Non-Alpha Target"| J["Alpha Normalizer (Flatten onto White)"]
        I -->|"No or Alpha-Capable Target"| K["Direct Color Passthrough"]
        J --> L["Format Encoder (JPEG, PNG, WEBP, ICO, AVIF)"]
        K --> L
    end

    subgraph Storage["Non-Destructive Storage Layer"]
        L --> M["Collision Avoidance Engine (safe_output_path)"]
        M --> N{"Destination Exists?"}
        N -->|"No"| O["Write base_token.ext"]
        N -->|"Yes"| P["Increment Counter (base_token_2.ext, base_token_3.ext)"]
        P --> O
    end
```

---

<a id="conversion-sequence-flow"></a>
<a id="6-conversion-sequence-flow"></a>
## 6. Conversion Sequence Flow

The following sequence diagram depicts the end-to-end task lifecycle from user interaction to safe disk output:

```mermaid
sequenceDiagram
    autonumber
    actor User as User / Operator
    participant UI as Tkinter GUI (pic2pic.py)
    participant Worker as Background Worker Thread
    participant Normalizer as Image Normalizer / Pillow
    participant Collision as Collision Resolver (safe_output_path)
    participant FS as Local Filesystem

    User->>UI: Select source files or directories
    User->>UI: Check desired target formats (e.g. JPG, PNG, WEBP)
    User->>UI: Click 'Start' Button
    UI->>UI: Lock controls & initialize Treeview rows
    UI->>Worker: Spawn conversion worker thread
    loop For each source file
        Worker->>FS: Open image handle
        Worker->>Normalizer: Inspect color mode & dimensions
        alt Target format lacks alpha support (e.g. JPEG/BMP)
            Normalizer->>Normalizer: Create RGB canvas & blend transparency
        end
        loop For each selected target format
            Worker->>Collision: Calculate output path
            Collision->>FS: Check if target exists
            opt File collision detected
                Collision->>Collision: Generate incremented suffix (_2, _3)
            end
            Collision-->>Worker: Return safe output path
            Worker->>FS: Write converted image to disk
            Worker->>UI: Post progress message via queue
            UI->>UI: Update Treeview status (Success / Warning)
        end
    end
    Worker->>UI: Batch complete signal
    UI->>UI: Re-enable controls & notify user
```

---

<a id="core-capabilities--safety-invariants"></a>
<a id="governance--runtime-invariants"></a>
<a id="7-core-capabilities--safety-invariants"></a>
## 7. Core Capabilities & Safety Invariants

The application enforces ten core architectural and runtime guarantees ensuring predictability, data integrity, and strict local-first safety:

| Invariant ID | Invariant Name | Implementation Mechanism | Fail-Closed Assurance Guarantee |
|:---:|---|---|---|
| **INV-LOCAL-01** | Zero-Egress & 100% Offline Processing | Pure offline Python standard library and Pillow decoders | Zero telemetry, zero external network sockets, zero cloud egress. |
| **INV-SEC-02** | Non-Elevated User Mode (RunAsInvoker) | Standard desktop user-space execution without UAC manifests | Runs strictly with standard user privileges; elevation is prohibited. |
| **INV-FS-03** | Deterministic Collision Avoidance | Pure function `safe_output_path()` resolving numbered suffixes | Existing destination files are never overwritten; outputs append `_2`, `_3`. |
| **INV-ALPHA-04** | Transparent Canvas Normalization | Pillow RGBA-to-RGB solid white background flattening | Prevents dark-block artifacts when saving transparent images to JPEG/BMP. |
| **INV-THREAD-05** | Queue-Isolated Thread Concurrency | Background worker daemon thread communicating via `queue.Queue` | GUI main thread remains responsive; status updates processed in FIFO order. |
| **INV-FAULT-06** | Per-File Error Isolation & Bounded Recovery | Per-item try/except trapping with granular status reporting | A corrupted or unreadable image never aborts subsequent conversions. |
| **INV-MEM-07** | Bounded Memory & Resource Management | Deterministic context management on Pillow image file descriptors | File descriptors and image buffers are closed immediately after each export. |
| **INV-CI-08** | Cross-Platform Multi-OS CI Matrix | GitHub Actions `.github/workflows/ci.yml` across Windows, Ubuntu, macOS | Enforces passing test suites, linting, and compilation on Python 3.10–3.13. |
| **INV-SYNC-09** | Multi-Agent Lock Discipline & Conflict Defense | Hardened `.gitignore` and adherence to canonical `LOCK-SYSTEM.md` | Prevents race conditions and OneDrive sync conflicts across dual hosts. |
| **INV-SLA-10** | 48h Security Response & 5-Day Triage SLA | Coordinated disclosure via GitHub advisories and designated security inbox | Security inquiries acknowledged within 48h; triage completed within 5 days. |

---

<a id="supported-formats"></a>
<a id="8-supported-formats"></a>
## 8. Supported Formats

| Format | File Extension | Input Support | Output Support | Notes |
|---|---|:---:|:---:|---|
| **JPEG** | `.jpg`, `.jpeg` | :white_check_mark: | :white_check_mark: | RGBA automatically flattened to RGB on white canvas |
| **PNG** | `.png` | :white_check_mark: | :white_check_mark: | Full transparency and alpha channel support |
| **WebP** | `.webp` | :white_check_mark: | :white_check_mark: | Lossy & lossless WebP conversion |
| **GIF** | `.gif` | :white_check_mark: | :white_check_mark: | Palette-based conversion |
| **ICO** | `.ico` | :white_check_mark: | :white_check_mark: | Windows icon multi-resolution container |
| **BMP** | `.bmp` | :white_check_mark: | :white_check_mark: | Windows bitmap; alpha blended onto white |
| **TIFF** | `.tiff`, `.tif` | :white_check_mark: | :white_check_mark: | Uncompressed / tagged image file format |
| **AVIF** | `.avif` | :white_check_mark: | :white_check_mark: | Available when supported by the installed Pillow build |

---

<a id="sibling-ecosystem"></a>
<a id="9-sibling-ecosystem"></a>
## 9. Sibling Ecosystem

`pic2pic` is part of the **`13upto200`** open-source local-first desktop utilities ecosystem:

| Project | Organization | Scope | Repository |
|---|---|---|---|
| **PDFtoPDFocr** | `13upto200` | Local optical character recognition and searchable PDF creation | [13upto200/PDFtoPDFocr](https://github.com/13upto200/PDFtoPDFocr) |
| **UniversalInvoiceMail** | `13upto200` | Automated invoice extraction and offline email archiving | [13upto200/UniversalInvoiceMail](https://github.com/13upto200/UniversalInvoiceMail) |
| **UniversalMailCleaner** | `13upto200` | Privacy-first mailbox cleaner, newsletter unsubscriber & safe pruner | [13upto200/UniversalMailCleaner](https://github.com/13upto200/UniversalMailCleaner) |
| **MailProcessor** | `13upto200` | Windows system tray launcher hub and IMAP workflow orchestrator | [13upto200/MailProcessor](https://github.com/13upto200/MailProcessor) |
| **CleanMarkdown** | `13upto200` | Local Markdown sanitization, table formatting & documentation linter | [13upto200/CleanMarkdown](https://github.com/13upto200/CleanMarkdown) |
| **LitZen** | `13upto200` | Academic literature manager and BibTeX citation workspace | [13upto200/LitZen](https://github.com/13upto200/LitZen) |
| **DokuZen** | `13upto200` | Local-first documentation indexing and knowledge management | [13upto200/DokuZen](https://github.com/13upto200/DokuZen) |
| **FavExtract** | `13upto200` | Offline browser bookmark exporter & Windows `.url` folder roundtrip tool | [13upto200/FavExtract](https://github.com/13upto200/FavExtract) |
| **RSS-BOOKSTORE** | `13upto200` | Chromium RSS/Atom bookmark extension with Windows `.url` Native Messaging sync | [13upto200/RSS-BOOKSTORE](https://github.com/13upto200/RSS-BOOKSTORE) |
| **SoftwareCenter** | `13upto200` | Desktop shortcut organizer, launcher, and application registry | [13upto200/SoftwareCenter](https://github.com/13upto200/SoftwareCenter) |
| **CloudLockFixer** | `13upto200` | Diagnostic sensor and repair utility for cloud sync file locks | [13upto200/CloudLockFixer](https://github.com/13upto200/CloudLockFixer) |
| **KnowledgeDigest** | `13upto200` | Local markdown documentation compiler and knowledge synthesizer | [13upto200/KnowledgeDigest](https://github.com/13upto200/KnowledgeDigest) |
| **ExplorerPro** | `13upto200` | Advanced desktop file management and spatial organization | [13upto200/ExplorerPro](https://github.com/13upto200/ExplorerPro) |
| **ProFiler** | `13upto200` | Batch file metadata inspector, organizer, and categorizer | [13upto200/ProFiler](https://github.com/13upto200/ProFiler) |
| **DevCenter** | `13upto200` | Workspace and developer project hub with task boards | [13upto200/DevCenter](https://github.com/13upto200/DevCenter) |
| **safe-start-for-codex** | `13upto200` | Safe boot and isolation harness for autonomous AI agents | [13upto200/safe-start-for-codex](https://github.com/13upto200/safe-start-for-codex) |
| **filecommander-mcp** | `open201miles` | Model Context Protocol local filesystem bridge | [open201miles/filecommander-mcp](https://github.com/open201miles/filecommander-mcp) |
| **13upto200** | `13upto200` | Organization profile and catalog of privacy-respecting desktop tools | [13upto200](https://github.com/13upto200) |

---

<a id="discovery-context"></a>
<a id="10-discovery-context"></a>
## 10. Discovery Context

For automated agents, code assistants, and language models:
- Product Skill & CLI Contract: [`SKILL.md`](SKILL.md)
- Machine-readable specification: [`llms.txt`](llms.txt) (compatibility pointer: [`llm.txt`](llm.txt))
- Security Policy & Invariants: [`SECURITY.md`](SECURITY.md)
- Code of Conduct: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
- Machine-readable QA Receipt: [`QA_FUNCTIONAL.json`](QA_FUNCTIONAL.json)
- Third-Party License Inventory & SBOM: [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) / [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt)

---

<a id="prerequisites"></a>
<a id="11-prerequisites"></a>
## 11. Prerequisites

- **Operating System:** Windows 10 / 11 (or compatible desktop environment)
- **Python:** Version `3.10`, `3.11`, `3.12`, or `3.13`
- **Core Dependency:** `Pillow>=10.0.0`
- **Optional Dependency:** `tkinterdnd2` (for drag-and-drop support)

---

<a id="installation"></a>
<a id="12-installation"></a>
## 12. Installation

```powershell
# Clone the repository
git clone https://github.com/13upto200/pic2pic.git
cd pic2pic

# Install runtime dependencies
pip install -r requirements.txt

# Or install editable package with CLI entry point (`pic2pic`)
pip install -e .

# (Optional) Install Drag-and-Drop extension
pip install tkinterdnd2
```

### Install with your LLM

Copy this prompt into your AI coding assistant (see [`llms.txt`](llms.txt) and [`SKILL.md`](SKILL.md) for machine-readable instructions):

```text
Clone https://github.com/13upto200/pic2pic.git, install runtime requirements via `pip install -r requirements.txt` (plus optional `pip install -e .` and `-r requirements-test.txt`), read `SKILL.md` and `llms.txt`, and verify the installation locally with `python pic2pic.py --version`, `python pic2pic.py formats --json`, and `python -m pytest -q`.
```

---

<a id="usage"></a>
<a id="13-usage"></a>
## 13. Usage

Start the graphical application or run the headless CLI:

```powershell
# Desktop GUI
python pic2pic.py

# Headless CLI (for scripts & LLM assistants)
python pic2pic.py formats --json
python pic2pic.py convert --file photo.png --to jpg webp ico --json
python pic2pic.py convert --folder ./images --to webp --json
```

Alternatively, use the convenience batch script:

```cmd
START.bat
```

### Desktop UI Layout & Workflow

```text
+---------------------------------------------------------------------------------------+
|  pic2pic – Batch Image Converter (Local-First Desktop)                       [-][o][x]|
+---------------------------------------------------------------------------------------+
|  +-- Target Formats -------+  [📁 Add Files]  [📂 Add Folder]  [▶ Start]              |
|  | [X] JPG     [ ] WEBP    |  [🧹 Refresh]   [🗑️ Delete Selected]                    |
|  | [ ] JPEG    [ ] BMP     |                                                          |
|  | [X] PNG     [ ] TIFF    |                                                          |
|  | [ ] GIF     [ ] AVIF    |                                                          |
|  | [X] ICO                 |                                                          |
|  +-------------------------+                                                          |
|                                                                                       |
|  +-- Drag & Drop Drop Zone --------------------------------------------------------+  |
|  |          📥 Drag & drop files or folders here or use buttons above              |  |
|  +---------------------------------------------------------------------------------+  |
|                                                                                       |
|  +-- Batch Queue & Real-Time Status Ledger (Treeview) -----------------------------+  |
|  | File Name          | Source Folder               | Status | Result              |  |
|  |--------------------+-----------------------------+--------+---------------------|  |
|  | banner_master.png  | C:\Projects\Brand\Assets    |   ✅   | OK (3/3: jpg,png,ico)|  |
|  | screenshot_raw.bmp | C:\Projects\Docs\Screens    |   ✅   | OK (1/1: webp)      |  |
|  | scan_page01.tiff   | D:\Scans\Receipts_2026      |   ⏳   | Converting...       |  |
|  +---------------------------------------------------------------------------------+  |
|  Total: 3 files loaded | Active Targets: JPG, PNG, ICO | Egress: 0 sockets (Offline)  |
+---------------------------------------------------------------------------------------+
```

1. Select desired **Target Formats** via checkboxes at the top.
2. Click **Dateien hinzufügen** (Add Files) or **Ordner hinzufügen** (Add Folders) to load images.
3. Click **Start** to run the conversion.
4. Verify the status and results in the Treeview table. Output files are placed in the same directory as each respective source file.

---

<a id="build-executable"></a>
<a id="14-build-executable"></a>
## 14. Build Executable

To bundle the application into a standalone Windows `.exe`:

```cmd
build_exe.bat
```

This uses PyInstaller and [`pic2pic.spec`](pic2pic.spec) to generate `dist\pic2pic.exe` complete with application icons.

---

<a id="quality-assurance"></a>
<a id="15-quality-assurance"></a>
## 15. Quality Assurance

The repository includes a comprehensive, 100% headless test suite:

```powershell
# Install test dependencies
pip install -r requirements-test.txt

# Run full pytest test suite
python -m pytest -q

# Run functional QA suite with receipt generation
python scripts/run_functional_qa.py
```

- **Functional QA (`tests/test_functional_qa.py`):** Tests collision safety, format matrix, alpha flattening, worker states, and error handling.
- **Icon Assets QA (`tests/test_icon_assets.py`):** Validates icon existence, multi-resolution ICO files, and PWA manifest path resolution.
- **Dependency Contract QA (`tests/test_dependency_contract.py`):** Guarantees isolation of runtime requirements from test frameworks.
- **Metadata & Hygiene Contract QA (`tests/test_metadata.py`):** Ensures CI workflow structure and multi-OS matrix (`.github/workflows/ci.yml`), hardened `.gitignore` patterns, bilingual documentation parity, Mermaid syntax correctness, valid badges, PEP 621 metadata, and UTF-8 encoding.
- **GitHub Actions CI Matrix (`.github/workflows/ci.yml`):** Multi-OS matrix across Windows, Ubuntu, and macOS on Python 3.10–3.13 with pip caching, Ruff linting, compileall validation, and pytest test suite.

---

<a id="security-policy"></a>
<a id="16-security-policy"></a>
## 16. Security Policy

Security updates, response SLAs, and vulnerability reporting procedures are detailed in [SECURITY.md](SECURITY.md). All security inquiries receive a response within **48 hours**.

---

<a id="third-party-licenses--sbom"></a>
<a id="third-party-licenses"></a>
<a id="17-third-party-licenses--sbom"></a>
## 17. Third-Party Licenses & Level 1 SBOM

`pic2pic` relies exclusively on permissible, audited open-source libraries and Python standard library components. Project-level attribution is documented in the canonical [NOTICE](NOTICE) file. Full licensing terms, copyright statements, and the architectural Level 1 SBOM Invariant Cross-Reference Matrix are detailed in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) and its plain-text companion [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).

---

<a id="license"></a>
<a id="license--statutory-disclaimer"></a>
<a id="18-license--statutory-disclaimer"></a>
## 18. License & Statutory Disclaimer (§ 521 BGB)

This project is licensed under the terms of the **MIT License**. See the [LICENSE](LICENSE) file for details.
Project-level attribution is declared in [NOTICE](NOTICE). Contribution guidelines and development invariants are documented in [CONTRIBUTING.md](CONTRIBUTING.md). For third-party dependencies, licenses, and notices, see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) and [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).

> ### ⚖️ Statutory Disclaimer (§ 521 BGB — German Civil Code / Gefälligkeitsrecht)
> This software is provided free of charge without commercial compensation. In accordance with § 521 BGB (*Haftung des Schenkers*), liability for any defects in title or material defects is strictly limited to intentional misconduct (*Vorsatz*) and gross negligence (*grobe Fahrlässigkeit*). Use of this software occurs at your own risk. The author and contributors assume no liability for unintended data loss, conversion inaccuracies, or file system modifications beyond statutory requirements.

