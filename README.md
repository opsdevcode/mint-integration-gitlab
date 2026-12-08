# mint-integration-gitlab

Plan-only `repo.gitlab.plan` Mint integration. Observation and plan consume a
supplied `mint.gitlab-ci-snapshot/v0` with identity, pipeline stages, and
optional CI job fixtures. There is no GitLab SDK, HTTP client, or token field.

`execute` is refused. Execution stays in the SpecMint lifecycle.

```bash
python scripts/run_conformance.py
mint integrations test --local .
```

GitHub Releases are canonical. This version is not on PyPI. There is no
`latest` tag and no PyPI token. Download the immutable prerelease, check
`SHA256SUMS`, then install the local wheel.

Do not pass a PAT. `mint apply` is not part of this integration.
Release Please owns prerelease tags. Public preview, not 1.0.

GitHub Releases are canonical (`opsdevcode.release/v0`). PyPI publication stays deferred.