"""Test suite for repository metadata, citation, governance, CI, and configuration."""

from pathlib import Path

try:
    import tomllib
except ImportError:
    try:
        import tomli as tomllib
    except ImportError:
        tomllib = None

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_pyproject() -> dict:
    assert tomllib is not None, "tomllib or tomli is required to parse pyproject.toml"
    with open(REPO_ROOT / "pyproject.toml", "rb") as f:
        return tomllib.load(f)


def test_pyproject_toml():
    pyproject_path = REPO_ROOT / "pyproject.toml"
    assert pyproject_path.exists(), "pyproject.toml must exist"
    content = pyproject_path.read_text(encoding="utf-8")
    assert 'name = "ai-elite-swr"' in content
    assert "CC-BY-4.0" in content
    assert 'requires-python = ">=3.10"' in content

    data = _load_pyproject()
    build_requires = data.get("build-system", {}).get("requires", [])
    assert any("setuptools>=77.0.3" in req for req in build_requires)

    project = data.get("project", {})
    assert project.get("name") == "ai-elite-swr"
    assert project.get("version") == "8.1.1"
    assert project.get("requires-python") == ">=3.10"
    assert project.get("license") == "CC-BY-4.0"
    assert set(project.get("license-files", [])) >= {"LICENSE", "NOTICE"}

    classifiers = project.get("classifiers", [])
    assert not any(c.startswith("License ::") for c in classifiers), (
        "PEP 639 license string must not be paired with License :: classifiers"
    )
    assert "Programming Language :: Python :: 3.12" in classifiers
    assert "Programming Language :: Python :: 3.13" in classifiers

    urls = project.get("urls", {})
    for key in ("Homepage", "Repository", "Documentation", "Issues", "Changelog", "Paper A DOI", "Paper B DOI"):
        assert key in urls, f"Missing project.urls[{key!r}]"

    setuptools_cfg = data.get("tool", {}).get("setuptools", {})
    assert setuptools_cfg.get("packages") == []
    assert setuptools_cfg.get("py-modules") == []

    pytest_cfg = data.get("tool", {}).get("pytest", {}).get("ini_options", {})
    addopts = pytest_cfg.get("addopts", "")
    assert "--basetemp" not in addopts, "Relative --basetemp must never be set in addopts (T-20261114-932985855)"
    assert "--strict-markers" in addopts
    assert pytest_cfg.get("xfail_strict") is True
    norecurse = set(pytest_cfg.get("norecursedirs", []))
    assert {".pytest_temp", ".pytest_tmp", ".venv", "venv", "_archive"}.issubset(norecurse)


def test_conftest_basetemp_anchor():
    conftest_path = REPO_ROOT / "conftest.py"
    assert conftest_path.exists(), "Root conftest.py must exist"
    content = conftest_path.read_text(encoding="utf-8")
    assert "def pytest_configure" in content
    assert 'config.rootpath / ".pytest_temp"' in content
    assert "config.option.basetemp is None" in content


def test_citation_cff():
    citation_path = REPO_ROOT / "CITATION.cff"
    assert citation_path.exists(), "CITATION.cff must exist"
    content = citation_path.read_text(encoding="utf-8")
    assert "cff-version:" in content
    assert "Synthetic Worldview Reconstruction" in content
    assert "10.5281/zenodo.18736737" in content
    assert "10.5281/zenodo.18736720" in content
    assert "family-names: Geiger" in content
    assert "given-names: Lukas" in content


def test_llms_txt():
    llms_path = REPO_ROOT / "llms.txt"
    assert llms_path.exists(), "llms.txt must exist"
    content = llms_path.read_text(encoding="utf-8")
    assert "Synthetic Worldview Reconstruction" in content
    assert "ai-elite-swr" in content
    assert "pyproject.toml" in content
    assert "SECURITY.md" in content
    assert "CONTRIBUTING.md" in content


def test_readme_structure():
    readme_path = REPO_ROOT / "README.md"
    assert readme_path.exists(), "README.md must exist"
    content = readme_path.read_text(encoding="utf-8")
    assert "Paper A" in content
    assert "Paper B" in content
    assert "NACHTRAG" in content or "Nachtrag" in content
    assert "License" in content
    assert "CC-BY 4.0" in content
    assert "## Verification & Testing" in content
    assert "SECURITY.md" in content
    assert "CONTRIBUTING.md" in content
    assert "CODE_OF_CONDUCT.md" in content


def test_governance_and_changelog_files():
    for rel in ("LICENSE", "NOTICE", "SECURITY.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md"):
        assert (REPO_ROOT / rel).exists(), f"{rel} must exist"

    security_text = (REPO_ROOT / "SECURITY.md").read_text(encoding="utf-8")
    assert "support@lukasgeiger.com" in security_text
    assert "/security/advisories/new" not in security_text

    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## [Unreleased]" in changelog_text

    issue_dir = REPO_ROOT / ".github" / "ISSUE_TEMPLATE"
    assert (issue_dir / "bug_report.md").exists()
    assert (issue_dir / "feature_request.md").exists()
    assert not (issue_dir / "config.yml").exists()


def test_ci_and_dependabot_workflows():
    ci_text = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for required in (
        "workflow_dispatch:",
        "concurrency:",
        "timeout-minutes:",
        "ubuntu-latest",
        "windows-latest",
        '"3.10"',
        '"3.13"',
        "ruff check",
        "compileall",
        "pytest",
        "pip install --no-deps --no-build-isolation --dry-run .",
    ):
        assert required in ci_text, f"ci.yml missing {required!r}"

    stale_text = (REPO_ROOT / ".github" / "workflows" / "stale.yml").read_text(encoding="utf-8")
    assert "concurrency:" in stale_text

    welcome_text = (REPO_ROOT / ".github" / "workflows" / "welcome.yml").read_text(encoding="utf-8")
    assert "endsWith(github.actor, '[bot]')" in welcome_text

    dependabot_text = (REPO_ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
    assert '"github-actions"' in dependabot_text
    assert '"pip"' in dependabot_text
