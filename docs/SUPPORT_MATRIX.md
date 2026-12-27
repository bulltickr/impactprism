# Support matrix

This document is the conservative compatibility contract for the current
release line. “Supported” means ImpactPrism has an implemented parser and
regression coverage for the shape listed here; it does not mean every package
manager feature, repository layout, or source-language construct is resolved.
A scan can still produce findings or a diagnostic when required evidence is
missing or malformed.

## Runtime and distribution

| Area | Supported contract | Boundary |
| --- | --- | --- |
| Python runtime | Python 3.10, 3.11, and 3.12 are exercised by the GitHub Actions matrix. The package metadata requires Python `>=3.10`. | Python versions newer than 3.12 are not part of the tested release matrix yet. |
| Installation | Editable installs and wheel installs from the repository’s release workflow are supported. | ImpactPrism is intentionally not published to PyPI in this phase. |
| Scan network behavior | Repository analysis is offline once the runtime and dependencies are installed. | Managed Action bootstrap may need access to the configured package artifacts; use the documented offline mode for pre-staged dependencies. |

## Repository inputs

| Ecosystem | Manifest inputs | Lockfile / resolution inputs | Notes |
| --- | --- | --- | --- |
| npm / JavaScript / TypeScript | `package.json` | `package-lock.json`, `npm-shrinkwrap.json`, `yarn.lock`, `pnpm-lock.yaml` | npm workspaces and explicit package roots are supported within the documented root and workspace boundaries. |
| Python | `pyproject.toml`, `Pipfile`, `requirements.txt` | `poetry.lock`, `uv.lock`, `Pipfile.lock`, or pinned `requirements.txt` | `pyproject.toml` covers PEP 621 and supported Poetry dependency tables; Python import matching uses the curated distribution/import map. |
| Go | `go.mod`, or a `go.work` workspace with member `go.mod` files | `go.sum` and `vendor/modules.txt` metadata | Go module and workspace roots are analyzed without running repository code. |

Auto-detection selects npm, Go, or Python from these repository markers. The
GitHub Action can select `npm`, `python`, or `go` explicitly. Unsupported or
ambiguous inputs are not treated as a clean scan: the CLI reports a diagnostic
or exits with the documented scanner-error status.

## CI entry points

The provider-neutral contract is the same on GitHub Actions, GitLab CI, Azure
Pipelines, Jenkins, or a local/self-hosted runner:

```bash
python scripts/ci.py verify
python scripts/ci.py action-smoke
python scripts/ci.py validate-ci-examples
python scripts/ci.py build
python scripts/checksums.py dist
```

The checked-in provider examples are templates and do not constitute hosted
provider validation. A copied configuration must be checked with that
provider’s own linter and runner policy. The GitHub dependency-review Action
v5.0.0 requires Actions Runner `v2.327.1+`; the repository workflow uses
`ubuntu-latest`. A self-hosted runner must satisfy that floor itself.

## Explicit non-support

The matrix does not promise complete dependency resolution, vulnerability
coverage, legal or CRA compliance, broad accuracy, arbitrary generated or
dynamic source resolution, or support for ecosystems outside npm, Python, and
Go. Missing lockfiles remain visible evidence gaps (`MISSING_LOCKFILE`), and a
malformed supported manifest or lockfile is a scanner diagnostic/mismatch, not
an implicit clean result. Python remediation apply is not currently supported;
the CLI must be used within the remediation boundaries documented in the
README.

For the machine-consumer contract, exit codes, and Action output boundaries,
see [Getting started](GETTING_STARTED.md), [CI portability](CI_PORTABILITY.md),
and [Dependency policy](DEPENDENCY_POLICY.md).
