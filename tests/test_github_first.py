from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
CI = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
MANIFEST = (ROOT / "mint-integration.json").read_text(encoding="utf-8")

WHEEL = "sha256:a1e1c0be20cc3a633fc1b8de470fe43cb3fb028671bae7291db42c61594a0c4b"
JSON = "sha256:9f3c7527fb719fb8f3c461e09be3f5fa7227034468f4ea3ade2cb8e382698027"


def test_readme_is_github_first() -> None:
    assert "GitHub Releases are canonical" in README
    assert "SHA256SUMS" in README
    assert "not on PyPI" in README
    assert "pypi.org/project/mint-integration-gitlab" not in README
    assert "mint apply" in README
    assert "mint.gitlab-ci-snapshot" in README


def test_ci_verifies_recorded_release_digests() -> None:
    assert "recorded wheel digest" in CI
    assert WHEEL.replace("sha256:", "") in CI
    assert JSON.replace("sha256:", "") in CI
    assert "v0.1.0-alpha.1" in CI
    assert "gh release create" not in CI
    assert "git tag" not in CI


def test_manifest_executable_is_gitlab() -> None:
    assert '"executable": "mint-integration-gitlab"' in MANIFEST
    assert '"identity": "repo.gitlab.plan"' in MANIFEST