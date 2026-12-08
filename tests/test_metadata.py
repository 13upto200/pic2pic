"""Contract test suite certifying discoverability, metadata, documentation parity, and security invariants for pic2pic."""

from pathlib import Path
import re
try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib


ROOT = Path(__file__).resolve().parents[1]


def test_readme_files_exist_and_language_switch():
    readme_en = ROOT / "README.md"
    readme_de = ROOT / "README_de.md"

    assert readme_en.exists(), "README.md must exist"
    assert readme_de.exists(), "README_de.md must exist"

    text_en = readme_en.read_text(encoding="utf-8")
    text_de = readme_de.read_text(encoding="utf-8")

    assert "[English](README.md)" in text_en
    assert "[Deutsch](README_de.md)" in text_en
    assert "[English](README.md)" in text_de
    assert "[Deutsch](README_de.md)" in text_de


def test_readme_quick_navigation_anchors():
    text_en = (ROOT / "README.md").read_text(encoding="utf-8")
    text_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "## 🧭 Quick Navigation" in text_en
    assert "## 🧭 Schnellnavigation" in text_de

    for anchor in [
        "#quick-reference",
        "#features",
        "#system-architecture",
        "#conversion-sequence-flow",
        "#core-capabilities--safety-invariants",
        "#supported-formats",
        "#sibling-ecosystem",
        "#discovery-context",
        "#prerequisites",
        "#installation",
        "#usage",
        "#build-executable",
        "#quality-assurance",
        "#security-policy",
        "#license",
    ]:
        assert f"({anchor})" in text_en, f"Missing anchor {anchor} in README.md"

    for anchor in [
        "#schnellübersicht",
        "#funktionen",
        "#systemarchitektur",
        "#konvertierungs-ablaufdiagramm",
        "#kernfähigkeiten--sicherheitsinvarianten",
        "#unterstützte-formate",
        "#geschwister-ökosystem",
        "#auffindbarkeit--llm-kontext",
        "#voraussetzungen",
        "#installation",
        "#bedienung",
        "#executable-erstellen",
        "#qualitätssicherung",
        "#sicherheitsrichtlinie",
        "#lizenz",
    ]:
        assert f"({anchor})" in text_de, f"Missing anchor {anchor} in README_de.md"


def test_readme_contains_mermaid_diagrams():
    text_en = (ROOT / "README.md").read_text(encoding="utf-8")
    text_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "```mermaid\ngraph TD" in text_en
    assert "```mermaid\nsequenceDiagram" in text_en
    assert "```mermaid\ngraph TD" in text_de
    assert "```mermaid\nsequenceDiagram" in text_de


def test_readme_badges_parity_and_test_count():
    text_en = (ROOT / "README.md").read_text(encoding="utf-8")
    text_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    common_badges = [
        "python-3.10",
        "Zero--Egress",
        "48h%20SLA",
        "13upto200",
        "LLM--Ready",
        "SKILL.md",
    ]
    for badge in common_badges:
        assert badge in text_en, f"Missing badge {badge} in README.md"
        assert badge in text_de, f"Missing badge {badge} in README_de.md"

    m_en = re.search(r"pytest-(\d+)%20passed", text_en)
    m_de = re.search(r"pytest-(\d+)%20passed", text_de)
    assert m_en and m_de, "Pytest badge missing in README.md or README_de.md"
    assert m_en.group(1) == m_de.group(1)


def test_security_policy_bilingual_and_sla_invariants():
    security_file = ROOT / "SECURITY.md"
    assert security_file.exists(), "SECURITY.md must exist"
    content = security_file.read_text(encoding="utf-8")

    assert "## English" in content
    assert "## Deutsch" in content
    assert "`0.2.x`" in content
    assert "`0.1.x`" in content
    assert "48 hours" in content or "48 Stunden" in content
    assert "https://github.com/13upto200/pic2pic/security/advisories/new" in content
    assert "support@lukasgeiger.com" in content
    assert "Local-First" in content
    assert "Zero Network Egress" in content or "Zero Egress" in content
    assert "Non-Elevation" in content or "Unprivileged" in content


def test_pyproject_pep639_metadata_and_urls():
    pyproject_file = ROOT / "pyproject.toml"
    assert pyproject_file.exists(), "pyproject.toml must exist"

    data = tomllib.loads(pyproject_file.read_text(encoding="utf-8"))
    project = data["project"]

    assert project["name"] == "pic2pic"
    assert project["version"] == "0.2.4"
    assert project["license"] == "MIT"
    assert project["license-files"] == ["LICENSE", "NOTICE", "THIRD_PARTY_LICENSES.md", "THIRD_PARTY_LICENSES.txt"]
    classifiers = project["classifiers"]
    assert not any(c.startswith("License ::") for c in classifiers), "PEP 639 forbids License :: classifier"
    assert "Operating System :: OS Independent" in classifiers

    scripts = project.get("scripts", {})
    assert scripts.get("pic2pic") == "pic2pic:main"

    setuptools_cfg = data.get("tool", {}).get("setuptools", {})
    assert "pic2pic" in setuptools_cfg.get("py-modules", [])
    assert "app_icon_loader" in setuptools_cfg.get("py-modules", [])

    urls = project["urls"]
    assert urls["Homepage"] == "https://github.com/13upto200/pic2pic"
    assert urls["Repository"] == "https://github.com/13upto200/pic2pic"
    assert urls["Documentation"] == "https://github.com/13upto200/pic2pic#readme"
    assert urls["Issues"] == "https://github.com/13upto200/pic2pic/issues"
    assert urls["Contributing"] == "https://github.com/13upto200/pic2pic/blob/main/CONTRIBUTING.md"
    assert urls["Changelog"] == "https://github.com/13upto200/pic2pic/blob/main/CHANGELOG.md"
    assert urls["Security"] == "https://github.com/13upto200/pic2pic/blob/main/SECURITY.md"
    assert urls["Parent Organization"] == "https://github.com/13upto200"
    assert urls["Product Skill"] == "https://github.com/13upto200/pic2pic/blob/main/SKILL.md"
    assert urls["Third-Party Licenses"] == "https://github.com/13upto200/pic2pic/blob/main/THIRD_PARTY_LICENSES.md"
    assert urls["Third-Party Licenses (Text)"] == "https://github.com/13upto200/pic2pic/blob/main/THIRD_PARTY_LICENSES.txt"
    assert urls["Notice"] == "https://github.com/13upto200/pic2pic/blob/main/NOTICE"
    assert urls["LLM Ready"] == "https://github.com/13upto200/pic2pic/blob/main/llms.txt"
    assert "Marketing Log" not in urls

    assert "ruff" in data.get("tool", {})
    assert "pytest" in data.get("tool", {})


def test_sibling_ecosystem_table_links():
    text_en = (ROOT / "README.md").read_text(encoding="utf-8")
    text_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    siblings = [
        "https://github.com/13upto200/PDFtoPDFocr",
        "https://github.com/13upto200/UniversalInvoiceMail",
        "https://github.com/13upto200/MailProcessor",
        "https://github.com/13upto200/CleanMarkdown",
        "https://github.com/13upto200/LitZen",
        "https://github.com/13upto200/DokuZen",
        "https://github.com/13upto200/FavExtract",
        "https://github.com/13upto200/RSS-BOOKSTORE",
        "https://github.com/13upto200/SoftwareCenter",
        "https://github.com/13upto200/CloudLockFixer",
        "https://github.com/13upto200/KnowledgeDigest",
        "https://github.com/13upto200/ExplorerPro",
        "https://github.com/13upto200/ProFiler",
        "https://github.com/13upto200/DevCenter",
        "https://github.com/13upto200/safe-start-for-codex",
        "https://github.com/open201miles/filecommander-mcp",
        "https://github.com/13upto200",
    ]
    for sibling in siblings:
        assert sibling in text_en, f"Missing sibling {sibling} in README.md"
        assert sibling in text_de, f"Missing sibling {sibling} in README_de.md"


def test_llms_txt_structure_and_timestamp():
    llms_file = ROOT / "llms.txt"
    assert llms_file.exists(), "llms.txt must exist"
    content = llms_file.read_text(encoding="utf-8")

    assert "## Last-checked: 2026-12-08" in content
    assert "https://github.com/13upto200/pic2pic" in content
    assert "Active Version: 0.2.4" in content
    assert "SKILL.md" in content
    assert "llm.txt" in content
    assert "Disambiguation" in content
    assert "Target Personas" in content


def test_changelog_recent_entry():
    changelog_file = ROOT / "CHANGELOG.md"
    assert changelog_file.exists(), "CHANGELOG.md must exist"
    content = changelog_file.read_text(encoding="utf-8")

    assert "2026-12-08" in content
    assert "13upto200/pic2pic" in content
    assert "Headless-CLI" in content


def test_git_hygiene_no_sync_conflicts():
    patterns = [
        re.compile(r".*\.sync-conflict-.*", re.IGNORECASE),
        re.compile(r".*\.conflict$", re.IGNORECASE),
        re.compile(r".*-CONFLIT-.*", re.IGNORECASE),
        re.compile(r".*conflicted copy.*", re.IGNORECASE),
    ]
    for item in ROOT.rglob("*"):
        if ".git" in item.parts or "__pycache__" in item.parts or ".pytest_cache" in item.parts:
            continue
        for pattern in patterns:
            assert not pattern.match(item.name), f"Detected sync conflict artifact: {item}"


def test_utf8_encoding_and_german_umlauts():
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")
    for char in ["ä", "ö", "ü", "ß"]:
        assert char in readme_de, f"German README_de.md must contain native umlaut '{char}'"
    assert "Ã¤" not in readme_de
    assert "Ã¶" not in readme_de
    assert "Ã¼" not in readme_de


def test_ci_workflow_structure_and_matrix():
    ci_file = ROOT / ".github" / "workflows" / "ci.yml"
    assert ci_file.exists(), "ci.yml must exist"
    content = ci_file.read_text(encoding="utf-8")

    assert "actions/checkout@v4" in content
    assert "actions/setup-python@v5" in content
    assert 'cache: "pip"' in content
    assert "cancel-in-progress: true" in content
    assert "timeout-minutes: 15" in content
    assert "ruff check ." in content
    assert "python -m compileall" in content
    assert "pytest" in content
    assert "windows-latest" in content
    assert "ubuntu-latest" in content
    assert "macos-latest" in content
    assert '"3.10"' in content
    assert '"3.13"' in content


def test_gitignore_hardened_patterns():
    gitignore_file = ROOT / ".gitignore"
    assert gitignore_file.exists(), ".gitignore must exist"
    content = gitignore_file.read_text(encoding="utf-8")

    for pat in [
        "*-CONFLIT-*",
        "*.sync-conflict-*",
        "*.conflict",
        "*-conflict-*",
        "*.lock",
        ".ruff_cache/",
        ".coverage",
        "htmlcov/",
        ".wheel-smoke/",
        "*.tmp",
        "*.bak",
        "*.log",
        "AUFGABEN.txt",
        "*MARKETING" + "-LOG.txt",
        "_reports/",
        "LOCK*.txt",
        "*.exe",
        "BCO.*",
    ]:
        assert pat in content, f"Missing hardened pattern '{pat}' in .gitignore"


def test_governance_invariants_table_parity():
    text_en = (ROOT / "README.md").read_text(encoding="utf-8")
    text_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    invariants = ["INV-LOCAL-01", "INV-SEC-02", "INV-FS-03", "INV-ALPHA-04", "INV-THREAD-05", "INV-FAULT-06", "INV-MEM-07", "INV-CI-08", "INV-SYNC-09", "INV-SLA-10"]
    for inv in invariants:
        assert inv in text_en
        assert inv in text_de


def test_third_party_licenses_inventory():
    licenses_file = ROOT / "THIRD_PARTY_LICENSES.md"
    assert licenses_file.exists()
    content = licenses_file.read_text(encoding="utf-8")
    for keyword in ["Pillow", "HPND", "PSF", "tkinterdnd2", "BSD-3", "pytest", "ruff", "PyInstaller"]:
        assert keyword in content


def test_version_parity_across_artifacts():
    import pic2pic

    assert getattr(pic2pic, "__version__", None) == "0.2.4"
    assert 'version = "0.2.4"' in (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "version-v0.2.4-blue" in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "version-v0.2.4-blue" in (ROOT / "README_de.md").read_text(encoding="utf-8")
    assert "Active Version: 0.2.4" in (ROOT / "llms.txt").read_text(encoding="utf-8")
    assert "## [0.2.4]" in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")


def test_pytest_configuration_flags():
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    pytest_opts = data.get("tool", {}).get("pytest", {}).get("ini_options", {})
    assert pytest_opts.get("addopts") == "-ra -v"
    assert pytest_opts.get("pythonpath") == "."
    assert pytest_opts.get("minversion") == "7.0"
    for dir_pat in [".git", "build", "dist", ".venv", ".pytest_tmp*"]:
        assert dir_pat in pytest_opts.get("norecursedirs", [])


def test_header_banner_asset_exists_and_linked():
    banner_file = ROOT / "assets" / "banner.svg"
    assert banner_file.exists()
    svg_content = banner_file.read_text(encoding="utf-8")
    assert "<svg" in svg_content and "</svg>" in svg_content
    assert 'viewBox="0 0 1200 280"' in svg_content
    assert "pic2pic" in svg_content
    assert "13UPTO200" in svg_content
    assert "v0.2.4" in svg_content
    assert "ZERO-EGRESS" in svg_content
    assert "assets/banner.svg" in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "assets/banner.svg" in (ROOT / "README_de.md").read_text(encoding="utf-8")


def test_lifecycle_workflows_present_and_guarded():
    stale_file = ROOT / ".github" / "workflows" / "stale.yml"
    welcome_file = ROOT / ".github" / "workflows" / "welcome.yml"
    auto_assign = ROOT / ".github" / "workflows" / "auto-assign.yml"
    label_sync = ROOT / ".github" / "workflows" / "label-sync.yml"
    labels_file = ROOT / ".github" / "labels.yml"

    for f in (stale_file, welcome_file, auto_assign, label_sync, labels_file):
        assert f.exists(), f"Missing workflow/config file: {f}"

    stale_content = stale_file.read_text(encoding="utf-8")
    assert "concurrency:" in stale_content
    assert "cancel-in-progress: true" in stale_content

    welcome_content = welcome_file.read_text(encoding="utf-8")
    assert "actions/first-interaction@v3" in welcome_content
    assert "cancel-in-progress: true" in welcome_content


def test_readme_18_point_quick_navigation_and_ui_schematic():
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    en_anchors = [
        '<a id="1-quick-reference"></a>',
        '<a id="2-target-personas--discoverability"></a>',
        '<a id="3-10-dimension-comparative-matrix"></a>',
        '<a id="4-features"></a>',
        '<a id="5-system-architecture"></a>',
        '<a id="6-conversion-sequence-flow"></a>',
        '<a id="7-core-capabilities--safety-invariants"></a>',
        '<a id="8-supported-formats"></a>',
        '<a id="9-sibling-ecosystem"></a>',
        '<a id="10-discovery-context"></a>',
        '<a id="11-prerequisites"></a>',
        '<a id="12-installation"></a>',
        '<a id="13-usage"></a>',
        '<a id="14-build-executable"></a>',
        '<a id="15-quality-assurance"></a>',
        '<a id="16-security-policy"></a>',
        '<a id="17-third-party-licenses--sbom"></a>',
        '<a id="18-license--statutory-disclaimer"></a>',
    ]
    de_anchors = [
        '<a id="1-schnellübersicht"></a>',
        '<a id="2-zielgruppen--auffindbarkeit"></a>',
        '<a id="3-10-dimensionen-vergleichsmatrix"></a>',
        '<a id="4-funktionen"></a>',
        '<a id="5-systemarchitektur"></a>',
        '<a id="6-konvertierungs-ablaufdiagramm"></a>',
        '<a id="7-kernfähigkeiten--sicherheitsinvarianten"></a>',
        '<a id="8-unterstützte-formate"></a>',
        '<a id="9-geschwister-ökosystem"></a>',
        '<a id="10-auffindbarkeit--llm-kontext"></a>',
        '<a id="11-voraussetzungen"></a>',
        '<a id="12-installation"></a>',
        '<a id="13-bedienung"></a>',
        '<a id="14-executable-erstellen"></a>',
        '<a id="15-qualitätssicherung"></a>',
        '<a id="16-sicherheitsrichtlinie"></a>',
        '<a id="17-drittanbieter-lizenzen--sbom"></a>',
        '<a id="18-lizenz--haftungsausschluss"></a>',
    ]
    for a in en_anchors:
        assert a in readme_en
    for a in de_anchors:
        assert a in readme_de

    assert "Desktop UI Layout & Workflow" in readme_en
    assert "Desktop-UI-Aufbau & Ablauf" in readme_de
    assert "Install with your LLM" in readme_en
    assert "Mit deinem LLM installieren" in readme_de


def test_readme_personas_disclaimer_and_community_files():
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    for p in ["[PERSONA-01]", "[PERSONA-02]", "[PERSONA-03]", "[PERSONA-04]"]:
        assert p in readme_en and p in readme_de
    assert "§ 521 BGB" in readme_en and "§ 521 BGB" in readme_de

    notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
    assert "13upto200/pic2pic" in notice
    assert "Copyright (c) 2026 Lukas Geiger" in notice

    contrib = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    assert "13upto200/pic2pic" in contrib
    assert "## English" in contrib and "## Deutsch" in contrib

    coc = (ROOT / "CODE_OF_CONDUCT.md").read_text(encoding="utf-8")
    assert "13upto200/pic2pic" in coc
    assert "## English" in coc and "## Deutsch" in coc


def test_pyproject_20_keywords():
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    keywords = data.get("project", {}).get("keywords", [])
    assert len(keywords) == 20
