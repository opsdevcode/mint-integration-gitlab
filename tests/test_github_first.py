from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
CI = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
MANIFEST = (ROOT / "mint-integration.json").read_text(encoding="utf-8")

WHEEL = "sha256:fd28d528e7270d5c8c85ab6164449cfe2f7b622d4d1a04d99d85602f3865dc0c"
JSON = "sha256:2040cdb01f68abc14238f932cb8cff69c83ff54451dfd921f21cd9b283c5ff3f"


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