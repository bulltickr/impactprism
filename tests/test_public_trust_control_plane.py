import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
PUBLISHED_COMPATIBILITY_VERSION = "0.4.8"


def test_compatibility_report_tracks_the_published_release_baseline():
    raw = (ROOT / "docs" / "COMPATIBILITY_REPORT.md").read_text(encoding="utf-8")

    # This report is durable evidence from the published v0.4.8 release. Keep
    # its release identity synchronized with the uploaded result asset.
    assert f"| Scanner version | `{PUBLISHED_COMPATIBILITY_VERSION}` |" in raw
    assert "| Cases | 10 |" in raw
    assert "| Result | 10/10 passed |" in raw
    assert "Network during scan | No" in raw
    assert "Repository code executed | No" in raw
    assert "Repository dependencies installed | No" in raw
    assert "releases/download/v0.4.8/compatibility-result.json" in raw
    assert "releases/download/v0.4.8/compatibility-result.json.sha256" in raw
    assert "Run 32556871118" in raw
    assert "releases/download/v0.4.7/compatibility-result.json" in raw
    assert "releases/download/v0.4.6/compatibility-result.json" in raw
    assert "releases/download/v0.4.4/compatibility-result.json" in raw
    assert "releases/download/v0.4.3/compatibility-result.json" in raw
    assert "releases/download/v0.4.2/compatibility-result.json" in raw
    assert "releases/download/v0.4.1/compatibility-result.json" in raw
    assert "0.4.0" not in raw
    assert "not yet attached to a versioned" not in raw


def test_trust_document_tracks_the_current_release_and_labels_history():
    raw = (ROOT / "docs" / "TRUST_AND_VERIFICATION.md").read_text(
        encoding="utf-8"
    )

    assert "v0.4.8 release" in raw
    assert "releases/tag/v0.4.8" in raw
    assert "impactprism-0.4.8-py3-none-any.whl" in raw
    assert "the v0.4.3 release asset contains" not in raw


def test_release_metadata_surfaces_are_explicit_and_synchronized():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    version = (ROOT / "src" / "impactprism" / "version.py").read_text(
        encoding="utf-8"
    )
    npm_marker = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))

    assert 'dynamic = ["version"]' in pyproject
    match = re.search(r'^__version__ = "([^"]+)"$', version, re.MULTILINE)
    assert match
    assert match.group(1) == PUBLISHED_COMPATIBILITY_VERSION
    assert npm_marker["version"] == match.group(1)
    assert npm_marker["private"] is True


def test_current_release_identity_is_consistent_across_public_surfaces():
    current_version = PUBLISHED_COMPATIBILITY_VERSION
    current_tag = f"v{current_version}"
    surfaces = {
        ROOT / "README.md": current_tag,
        ROOT / "action" / "README.md": current_tag,
        ROOT / "docs" / "GETTING_STARTED.md": current_tag,
        ROOT / "docs" / "INSTALLING.md": current_tag,
        ROOT / "docs" / "RELEASING.md": current_tag,
        ROOT / "docs" / "TRUST_AND_VERIFICATION.md": current_tag,
        ROOT / "docs" / "COMPATIBILITY_REPORT.md": current_tag,
        ROOT / "docs" / "COMPATIBILITY_COVERAGE.md": current_tag,
        ROOT / "CHANGELOG.md": f"## {current_version}",
    }

    for path, marker in surfaces.items():
        assert marker in path.read_text(encoding="utf-8"), path


def test_action_readme_tracks_the_current_published_release():
    raw = (ROOT / "action" / "README.md").read_text(encoding="utf-8")

    assert "bulltickr/impactprism@0d66d19163a2b496fc3b4bd972cce62592430e1a # v0.4.8" in raw
    assert "current synchronized release is `v0.4.8`" in raw
    assert "bulltickr/impactprism@v0.4.7" not in raw
    assert "current synchronized release is `v0.4.7`" not in raw


def test_installing_docs_use_an_immutable_source_reference():
    raw = (ROOT / "docs" / "INSTALLING.md").read_text(encoding="utf-8")

    assert "git+https://github.com/bulltickr/impactprism.git@0d66d19163a2b496fc3b4bd972cce62592430e1a" in raw
    assert "git+https://github.com/bulltickr/impactprism.git@v0.4.8" not in raw
    assert "rather than a mutable branch or tag" in raw


def test_contributor_path_is_public_and_actionable():
    raw = (ROOT / "docs" / "CONTRIBUTOR_QUICKSTART.md").read_text(
        encoding="utf-8"
    )
    contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    pr_template = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(
        encoding="utf-8"
    )

    assert "python -m pip install -e \".[test]\"" in raw
    assert "python scripts/ci.py verify" in raw
    assert "docs/ADDING_FIXTURES.md" in raw
    assert "docs/REPRODUCTION_INTAKE.md" in raw
    assert "docs/CI_PORTABILITY.md" in raw
    assert "Security concerns belong in the private security-reporting path" in raw
    assert "docs/CONTRIBUTOR_QUICKSTART.md" in contributing
    assert "Public-data review completed" in pr_template
    assert "Compatibility, limitation, and migration impact" in pr_template


def test_provider_neutral_verify_includes_python_syntax_gate():
    ci = (ROOT / "scripts" / "ci.py").read_text(encoding="utf-8")
    portability = (ROOT / "docs" / "CI_PORTABILITY.md").read_text(encoding="utf-8")

    assert '"syntax": syntax' in ci
    assert "def syntax()" in ci
    assert "    syntax()\n    test()" in ci
    assert "python scripts/ci.py syntax" in portability
    assert "Syntax check, test, conformance" in portability


def test_getting_started_documents_machine_consumer_contract():
    raw = (ROOT / "docs" / "GETTING_STARTED.md").read_text(encoding="utf-8")

    assert "Consuming results in automation" in raw
    assert "`0` means no supported findings" in raw
    assert "`1` means findings were emitted" in raw
    assert "`2` means the repository could not be\nscanned" in raw
    assert "--report impactprism-reports/report.json" in raw
    assert "--evidence impactprism-reports/evidence.json" in raw
    assert "--json > impactprism-reports/stdout.json" in raw
    assert "SARIF is an\nAction output" in raw
    assert "OUTPUT_CONTRACT.md" in raw


def test_getting_started_documents_runner_and_boundary_checklist():
    raw = (ROOT / "docs" / "GETTING_STARTED.md").read_text(encoding="utf-8")

    assert "Self-hosted and boundary checklist" in raw
    assert "Python `3.10+`" in raw
    assert "npm, Python, and Go" in raw
    assert "MISSING_LOCKFILE" in raw
    assert "malformed supported manifest" in raw
    assert "offline` installation mode" in raw
    assert "Actions Runner `v2.327.1+`" in raw
    assert "CI portability" in raw


def test_support_matrix_tracks_runtime_inputs_and_provider_boundaries():
    raw = (ROOT / "docs" / "SUPPORT_MATRIX.md").read_text(encoding="utf-8")
    workflow = (WORKFLOWS / "ci.yml").read_text(encoding="utf-8")
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")

    assert "Python 3.10, 3.11, and 3.12" in raw
    assert 'requires-python = ">=3.10"' in pyproject
    for version in ('"3.10"', '"3.11"', '"3.12"'):
        assert version in workflow
    for marker in ("package.json", "pyproject.toml", "Pipfile", "requirements.txt", "go.mod", "go.work"):
        assert f"`{marker}`" in raw
    for lockfile in ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "uv.lock", "Pipfile.lock", "go.sum", "vendor/modules.txt"):
        assert f"`{lockfile}`" in raw
    assert "python scripts/ci.py verify" in raw
    assert "Actions Runner `v2.327.1+`" in raw
    assert "Python remediation apply is not currently supported" in raw


def test_output_contract_covers_all_published_schemas_and_adapter_versions():
    raw = (ROOT / "docs" / "OUTPUT_CONTRACT.md").read_text(encoding="utf-8")
    for schema in (
        "scan-report.schema.json",
        "evidence-pack.schema.json",
        "delta.schema.json",
        "cli-error.schema.json",
        "doctor.schema.json",
    ):
        assert f"schemas/{schema}" in raw
        assert (ROOT / "docs" / "schemas" / schema).is_file()
    assert "SARIF `2.1.0`" in raw
    assert "CycloneDX `1.6`" in raw
    assert "updated fixtures, a changelog entry" in raw


def test_contributor_docs_bound_quality_tool_claims():
    raw = (ROOT / "docs" / "CONTRIBUTOR_QUICKSTART.md").read_text(
        encoding="utf-8"
    )

    assert "does not currently enforce a formatter, linter" in raw
    assert "absence of a coverage" in raw
    assert "number as an accuracy claim" in raw
    assert "git diff --check" in raw


def test_expanded_compatibility_coverage_links_the_durable_release_result():
    raw = (ROOT / "docs" / "COMPATIBILITY_COVERAGE.md").read_text(encoding="utf-8")

    assert "10/10 passed" in raw
    assert "d409c105766d18207a7affa9eda93e049f6a3538d3c8efe02f41e175084ce459" in raw
    assert "releases/download/v0.4.8/compatibility-result.json" in raw
    assert "releases/download/v0.4.8/compatibility-result.json.sha256" in raw
    assert "releases/download/v0.4.7/compatibility-result.json" not in raw
    assert "not a release asset" not in raw
    assert "npm-chalk" in raw
    assert "python-httpx" in raw
    assert "go-chi" in raw


def test_compatibility_artifact_retention_is_longer_than_default_short_lived_runs():
    raw = (WORKFLOWS / "compatibility.yml").read_text(encoding="utf-8")

    assert "workflow_dispatch:" in raw
    assert "contents: read" in raw
    assert "contents: write" not in raw
    assert "retention-days: 90" in raw


def test_dependency_review_is_read_only_and_immutably_pinned():
    raw = (WORKFLOWS / "dependency-review.yml").read_text(encoding="utf-8")

    assert "pull_request:" in raw
    assert "contents: read" in raw
    assert "contents: write" not in raw
    assert "actions/dependency-review-action@a1d282b36b6f3519aa1f3fc636f609c47dddb294 # v5.0.0" in raw
    assert "fail-on-severity: high" in raw


def test_dependency_review_runner_requirement_is_documented():
    policy = (ROOT / "docs" / "DEPENDENCY_POLICY.md").read_text(encoding="utf-8")
    workflow = (WORKFLOWS / "dependency-review.yml").read_text(encoding="utf-8")

    assert "actions/dependency-review-action` v5.0.0" in policy
    assert "Actions Runner v2.327.1 or newer" in policy
    assert "`ubuntu-latest`" in policy
    assert "runs-on: ubuntu-latest" in workflow


def test_scorecard_publishes_sarif_with_minimal_explicit_permissions():
    raw = (WORKFLOWS / "scorecard.yml").read_text(encoding="utf-8")

    assert "permissions:\n  contents: read" in raw
    assert "permissions: read-all" not in raw
    assert "ossf/scorecard-action@fa7117db83c52d787ae5a89f350999701505d78e # v2.5.0" in raw
    assert "github/codeql-action/upload-sarif@33d7b85da1a04171e211befe2c739303b9a4c066 # v4.39.3" in raw
    assert "publish_results: true" in raw
    assert "id-token: write" in raw
    assert "security-events: write" in raw
    assert "contents: write" not in raw


def test_feedback_routes_do_not_point_to_disabled_discussions():
    support = (ROOT / "SUPPORT.md").read_text(encoding="utf-8")
    config = (ROOT / ".github" / "ISSUE_TEMPLATE" / "config.yml").read_text(
        encoding="utf-8"
    )

    assert "/discussions" not in support
    assert "/discussions" not in config
    assert "usage_question.yml" in support
    assert "compatibility_report.yml" in support


def test_private_workspace_is_explicitly_excluded_from_public_history():
    raw = (ROOT / ".gitignore").read_text(encoding="utf-8")

    assert "\n.private/\n" in raw
    assert "commercial planning" in raw


def test_compatibility_intake_routes_external_reports_through_the_review_contract():
    raw = (ROOT / ".github" / "ISSUE_TEMPLATE" / "compatibility_report.yml").read_text(
        encoding="utf-8"
    )

    assert "REPRODUCTION_INTAKE.md" in raw
    assert "sanitized-external" in raw
    assert "Review-only scan command" in raw
    assert "not an accuracy score or compliance claim" in raw
