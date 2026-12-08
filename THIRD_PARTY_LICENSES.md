# Third-Party Licenses & Dependency Inventory

This document provides a comprehensive inventory of all third-party software libraries, tools, and dependencies utilized by **pic2pic** (`13upto200/pic2pic`), including their respective licenses, copyright holders, and usage scopes.

Last updated: **2026-12-08** (Audited for Bilingual CONTRIBUTING.md Guidelines, Level 1 SBOM, RunAsInvoker Non-Elevation & Canonical NOTICE Attribution)

For project-level attribution, see the canonical [NOTICE](NOTICE) file. Development and contribution guidelines are detailed in [CONTRIBUTING.md](CONTRIBUTING.md). A plain-text companion version of this audit is maintained in [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).

---

## 1. Runtime Dependencies

### Pillow (PIL Fork)
- **Project:** [python-pillow/Pillow](https://github.com/python-pillow/Pillow)
- **Scope:** Core image decoding, format conversion, RGBA-to-RGB flattening, WebP/ICO/TIFF processing
- **License:** HPND (Historical Permission Notice and Disclaimer) / PIL Software License
- **Copyright:** (c) 1997-2011 by Secret Labs AB, 1995-2011 by Fredrik Lundh, 2010-2026 by Jeffrey A. Clark and contributors
- **Notice:**
  > Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation, and that the name of Secret Labs AB or the author not be used in advertising or publicity pertaining to distribution of the software without specific, written prior permission.

### Python Standard Library (Tkinter, threading, queue, pathlib)
- **Project:** Python Software Foundation
- **Scope:** Desktop user interface, background worker threading, queue IPC, path resolution
- **License:** Python Software Foundation License Version 2 (PSFL-2.0)
- **Copyright:** (c) 2001-2026 Python Software Foundation; All Rights Reserved.

---

## 2. Optional Runtime Dependencies

### tkinterdnd2
- **Project:** [petasis/tkinterdnd2](https://github.com/petasis/tkinterdnd2)
- **Scope:** Optional native drag-and-drop file ingestion into Tkinter window
- **License:** BSD-3-Clause / MIT equivalent (TkDnD wrapper license)
- **Copyright:** (c) George Petasis and contributors

---

## 3. Development, Build & Quality Assurance Tooling

### pytest
- **Project:** [pytest-dev/pytest](https://github.com/pytest-dev/pytest)
- **Scope:** Headless unit, functional, icon, and metadata contract test runner
- **License:** MIT License
- **Copyright:** (c) 2004-2026 Holger Krekel and pytest-dev contributors

### Ruff
- **Project:** [astral-sh/ruff](https://github.com/astral-sh/ruff)
- **Scope:** High-performance Python linter and code formatting hygiene validation
- **License:** MIT License / Apache License 2.0
- **Copyright:** (c) 2023-2026 Astral Software Inc.

### PyInstaller
- **Project:** [pyinstaller/pyinstaller](https://github.com/pyinstaller/pyinstaller)
- **Scope:** Standalone Windows executable packager (`dist/pic2pic.exe`)
- **License:** GPL-2.0 with PyInstaller Exception (allowing unencumbered commercial distribution of bundled executables)
- **Copyright:** (c) 2005-2026 PyInstaller Development Team

---

## 4. Level 1 SBOM & Invariant Cross-Reference Matrix

The following matrix maps the architectural runtime invariants (`INV-LOCAL-01` to `INV-SLA-10`) to the underlying open-source components and validation mechanisms:

| Invariant ID | Invariant Scope | Underlying Implementation / Component | Applicable License | Compliance Assurance |
|:---:|---|---|---|---|
| **INV-LOCAL-01** | Zero-Egress / 100% Offline | Python Standard Library (`pathlib`, `threading`, `queue`) | PSFL-2.0 | Pure offline execution; zero external sockets |
| **INV-SEC-02** | Non-Elevation (RunAsInvoker) | Native Windows User-Mode Execution | N/A | Strictly unprivileged execution; UAC non-elevation |
| **INV-FS-03** | Collision Avoidance | `safe_output_path()` in `pic2pic.py` | MIT | Deterministic `_2`, `_3` suffixing; zero overwriting |
| **INV-ALPHA-04** | Transparency Normalization | Pillow (`PIL.Image`, `PIL.ImageOps`) | HPND | RGBA-to-RGB white canvas flattening for JPEG/BMP |
| **INV-THREAD-05** | Queue-Isolated Concurrency | `threading.Thread`, `queue.Queue` | PSFL-2.0 | Daemon worker with FIFO UI thread dispatch |
| **INV-FAULT-06** | Bounded Error Trapping | Granular exception boundaries per file | MIT | Corrupted files flagged without interrupting queue |
| **INV-MEM-07** | Bounded Memory Management | Deterministic context managers & buffers | HPND / PSFL-2.0 | Immediate file descriptor closures post-export |
| **INV-CI-08** | Multi-OS CI Matrix | GitHub Actions `.github/workflows/ci.yml` | MIT | Ubuntu, Windows, macOS on Python 3.10–3.13 |
| **INV-SYNC-09** | Multi-Agent Lock Defense | Canonical `LOCK-SYSTEM.md` & `.gitignore` | MIT | Fail-closed lock checks & sync conflict filtering |
| **INV-SLA-10** | 48h Security Response SLA | Coordinated Vulnerability Disclosure (`SECURITY.md`) | MIT | 48h acknowledgement & 5-day triage SLA |

---

## 5. Compliance & Distribution Assurance

1. **Zero Proprietary Bloat:** `pic2pic` does not incorporate closed-source binary blobs, proprietary DRM, or unverified remote telemetry libraries.
2. **Local-First Air-Gapped Operation:** No third-party dependency initiates outbound HTTP, HTTPS, WebSocket, or telemetry connections during image processing operations.
3. **Redistribution Compatibility:** All runtime dependencies are distributed under permissive open-source licenses (HPND, PSFL, BSD, MIT) fully compatible with the overarching project's **MIT License**.
4. **Zero-Copyleft Runtime Boundary:** All core runtime dependencies operate strictly under permissive open-source licenses (HPND, PSFL, BSD-3-Clause, MIT). Build tooling using GPL-2.0 (PyInstaller) explicitly carries the PyInstaller exception, guaranteeing no copyleft contamination to packaged executables.
5. **Unprivileged RunAsInvoker Execution:** The application and all bundled third-party libraries require only unprivileged user mode execution without UAC elevation.
6. **Statutory Warranty & Liability Limitation:** Distributed free of charge subject to § 521 BGB (*Gefälligkeitsrecht* / gratuitous donation), strictly limiting defect liability to intent and gross negligence.

