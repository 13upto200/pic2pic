# Security Policy / Sicherheitsrichtlinie

> **Response times:** This is a small open-source project. All response times named in this repository are goals, not commitments.
>
> **Antwortzeiten:** Dies ist ein kleines Open-Source-Projekt. Alle in diesem Repository genannten Antwortzeiten sind Ziele, keine Zusagen.

[English](#english) | [Deutsch](#deutsch)

---

<a name="english"></a>
## English

### Supported Versions

We provide security updates and maintenance patches for the following versions of pic2pic:

| Version | Supported | Status |
|---------|-----------|--------|
| `0.2.x` | :white_check_mark: | Active Security Support |
| `0.1.x` | :white_check_mark: | Maintenance / Critical Fixes Only |
| `< 0.1.0` | :x: | End of Life (Upgrade Recommended) |

### Reporting a Vulnerability

If you discover a potential security vulnerability in pic2pic, please do NOT open a public issue. We follow coordinated vulnerability disclosure:

1. **GitHub Private Vulnerability Reporting (Preferred):**
   Navigate to [Security > Advisories > Report a vulnerability](https://github.com/13upto200/pic2pic/security/advisories/new) in the GitHub repository to open a confidential report.
2. **Direct Contact:**
   Send an email to:
   - `kontakt@lukas-geiger-ai.de`

Include as much information as possible:
- Steps to reproduce the issue
- Proof of Concept (PoC) or sample file
- Potential impact and affected components
- pic2pic version, Python version, Pillow version, and operating system environment

### Response SLA

- **Initial Response & Confirmation:** Within **48 hours**.
- **Triage & Severity Assessment:** Within **5 business days**.
- **Remediation & Patch Release:** Coordinated patch published via GitHub release and private advisory disclosure.

### Core Security Invariants

pic2pic is designed with a defense-in-depth, local-first architecture:

1. **100% Local-First & Zero Network Egress:**
   The application operates strictly locally on your machine. It makes zero telemetry calls, contains no trackers, and communicates with no external cloud servers or web services.
2. **Unprivileged Non-Elevation Execution:**
   pic2pic runs entirely within standard user space. It never requests or requires administrative (UAC) elevation.
3. **Non-Destructive Collision-Avoidance File Naming:**
   Existing files are never silently overwritten. If an output target file already exists, a numerical suffix is generated (`foto_jpg_2.jpg`, `foto_jpg_3.jpg`), preserving source files and prior conversion outputs.
4. **Safe Image Decoding & Alpha Flattening:**
   Image processing relies strictly on verified Pillow decoders. Transparency stripping creates solid white canvas backgrounds without executing embedded code, macros, or shell commands.
5. **Sandboxed Local File I/O:**
   Conversions only write adjacent output files in the user-selected input directory. The application does not mutate registry entries, system folders, or remote network shares.

---

<a name="deutsch"></a>
## Deutsch

### Unterstützte Versionen

Sicherheitsupdates und Patches werden für folgende pic2pic-Versionen bereitgestellt:

| Version | Unterstützt | Status |
|---------|-------------|--------|
| `0.2.x` | :white_check_mark: | Aktiver Sicherheits-Support |
| `0.1.x` | :white_check_mark: | Wartungsmodus / Nur kritische Fehler |
| `< 0.1.0` | :x: | End of Life (Upgrade empfohlen) |

### Melden einer Schwachstelle

Wenn Sie eine Sicherheitslücke in pic2pic vermuten, eröffnen Sie bitte KEIN öffentliches Issue. Wir bitten um vertrauliche Koordinierung:

1. **GitHub Private Vulnerability Reporting (Bevorzugt):**
   Navigieren Sie im GitHub-Repository zu [Security > Advisories > Report a vulnerability](https://github.com/13upto200/pic2pic/security/advisories/new) für einen vertraulichen Bericht.
2. **Direkter Kontakt:**
   Senden Sie eine E-Mail an:
   - `kontakt@lukas-geiger-ai.de`

Bitte fügen Sie Ihrem Bericht folgende Details bei:
- Schritte zur Reproduktion der Schwachstelle
- Proof-of-Concept (PoC) oder Beispieldatei
- Potenzielle Auswirkungen und betroffene Komponenten
- pic2pic-Version, Python-Version, Pillow-Version und Betriebssystemumgebung

### Reaktionszeiten (SLA)

- **Erste Rückmeldung:** Innerhalb von **48 Stunden**.
- **Triage & Risikobewertung:** Innerhalb von **5 Werktagen**.
- **Bereitstellung eines Fixes:** Koordiniertes Release über GitHub-Advisory und neue Patch-Version.

### Sicherheits- und Datenschutz-Invarianten

1. **100% Local-First & Null Datenausleitung (Zero Egress):**
   pic2pic agiert vollständig lokal auf Ihrem Rechner. Es werden keinerlei Telemetriedaten, Trackingsignale oder Cloud-Synchronisationen ausgeführt.
2. **Unprivilegierter Betrieb (Non-Elevation):**
   Die Anwendung läuft strikt mit Standard-Benutzerrechten und verlangt niemals UAC-Administratorrechte.
3. **Nicht-destruktiver Kollisionsschutz:**
   Vorhandene Zieldateien werden niemals überschrieben. Kollisionen werden durch deterministische Namensanhänge (`_2`, `_3`) aufgelöst, sodass Originale und frühere Ergebnisse unversehrt bleiben.
4. **Sichere Bilddekodierung & Alpha-Kanal-Glättung:**
   Bildtransformationen erfolgen über Pillow-Bibliotheksroutinen ohne Skriptausführung. Transparenz wird bei Formaten ohne Alpha-Kanal sauber auf Weiß gemerged.
5. **Lokale Pfad-Isolation:**
   Schreibzugriffe beschränken sich ausschließlich auf das vom Nutzer gewählte Zielverzeichnis. Es finden keine Modifikationen an Registry oder Systemdateien statt.
