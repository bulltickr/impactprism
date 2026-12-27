from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "release-artifacts.yml"
ACTION_MANIFEST = ROOT / "action" / "action.yml"


def _workflow_text() -> str:
    return WORKFLOW.read_text(encoding="utf-8")


def test_release_workflow_uses_explicit_github_release_artifacts():
    raw = _workflow_text()

    assert "on:\n  workflow_dispatch:" in raw
    assert "release-tag:" in raw
    assert "type: string" in raw
    assert "fetch-depth: 0" in raw
    assert '- name: Verify checkout is the requested tag' in raw
    assert 'git rev-list -n 1 "refs/tags/$RELEASE_TAG"' in raw
    assert 'git rev-parse HEAD' in raw
    assert "permissions:\n  contents: read" in raw
    assert "    permissions:\n      contents: write" in raw
    assert "      id-token: write" in raw
    assert "      attestations: write" in raw
    assert "python -m build --no-isolation --sdist --wheel --outdir dist" in raw
    assert "python scripts/verify_release_artifacts.py dist" in raw
    assert "python scripts/checksums.py --strict dist" in raw
    assert 'gh release upload "$RELEASE_TAG" dist/*.whl dist/*.tar.gz dist/SHA256SUMS' in raw
    assert "SHA256SUMS" in raw
    assert "python -m pip install --no-index --no-deps --target .release-wheel dist/*.whl" in raw
    assert "benchmarks/compatibility/prepare.py" in raw
    assert "benchmarks/compatibility/run.py" in raw
    assert '"$RUNNER_TEMP/compatibility-result.json"' in raw
    assert "--file \"$RUNNER_TEMP/compatibility-result.json\"" in raw
    assert '"$RUNNER_TEMP/compatibility-result.json.sha256"' in raw
    assert 'gh release upload "$RELEASE_TAG" dist/*' in raw
    assert '--clobber' not in raw
    assert "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6" in raw
    assert "subject-path: dist/*" in raw
    assert "pypa/gh-action-pypi-publish" not in raw
    assert "PYPI_API_TOKEN" not in raw


def test_release_workflow_verifies_before_building_and_uploading():
    raw = _workflow_text()

    metadata = raw.index("- name: Verify release metadata")
    tests = raw.index("- name: Run release tests")
    build = raw.index("- name: Build release distributions")
    compatibility = raw.index("- name: Run release compatibility corpus")
    checksums = raw.index("- name: Generate SHA-256 checksums")
    upload = raw.index("- name: Upload artifacts to the GitHub Release")

    assert "GITHUB_REF_TYPE: tag" in raw[metadata:tests]
    assert "GITHUB_REF_NAME: ${{ inputs.release-tag }}" in raw[metadata:tests]
    assert "python scripts/check_release.py" in raw[metadata:tests]
    checkout = raw.index("- name: Verify checkout is the requested tag")
    assert checkout < metadata
    assert "python scripts/ci.py conformance" in raw[tests:build]
    assert "python scripts/ci.py correctness" in raw[tests:build]
    assert metadata < tests < build < compatibility < checksums < upload


def test_release_workflow_is_draft_first_and_refuses_published_release_mutation():
    raw = _workflow_text()

    prepare = raw.index("- name: Prepare draft GitHub Release")
    upload = raw.index("- name: Upload artifacts to the GitHub Release")
    publish = raw.index("- name: Publish completed GitHub Release")

    assert 'gh release create "$RELEASE_TAG"' in raw[prepare:upload]
    assert "--draft" in raw[prepare:upload]
    assert "--verify-tag" in raw[prepare:upload]
    assert "isDraft" in raw[prepare:upload]
    assert "already published; immutable releases cannot be modified" in raw[prepare:upload]
    assert 'gh release upload "$RELEASE_TAG" dist/*.whl dist/*.tar.gz dist/SHA256SUMS' in raw[upload:publish]
    assert '"$RUNNER_TEMP/compatibility-result.json.sha256"' in raw[upload:publish]
    assert 'gh release edit "$RELEASE_TAG" --draft=false' in raw[publish:]
    assert prepare < upload < publish
    assert "types: [published]" not in raw


def test_action_manifest_keeps_ecosystem_input_nested():
    raw = ACTION_MANIFEST.read_text(encoding="utf-8")

    assert '  ecosystem:\n    description: "Ecosystem to scan. Valid values: auto|npm|python|go."' in raw
    assert "\n  description: \"Ecosystem to scan." not in raw


def test_action_manifest_exposes_explicit_bootstrap_modes():
    raw = ACTION_MANIFEST.read_text(encoding="utf-8")

    assert "  install-mode:" in raw
    assert "  python-command:" in raw
    assert "inputs.install-mode == 'managed'" in raw
    assert "inputs.install-mode == 'offline'" in raw
    assert "PIP_NO_INDEX=1" in raw
    assert "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0" in raw
    assert "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2" in raw


def test_action_readme_tracks_pinned_public_examples():
    raw = (ROOT / "action" / "README.md").read_text(encoding="utf-8")

    assert "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1" in raw
    assert "bulltickr/impactprism@0d66d19163a2b496fc3b4bd972cce62592430e1a # v0.4.8" in raw
    assert "github/codeql-action/upload-sarif@33d7b85da1a04171e211befe2c739303b9a4c066 # v4.39.3" in raw


def test_action_manifest_exposes_common_scan_controls_and_safe_upload_path():
    raw = ACTION_MANIFEST.read_text(encoding="utf-8")

    for name in ("exclude", "config-path", "baseline-path", "delta-path"):
        assert f"  {name}:" in raw
    assert "path: ${{ steps.run.outputs.output-dir }}" in raw
    assert "INPUT_BASELINE_PATH: ${{ inputs.baseline-path }}" in raw


def test_pypi_publishing_workflow_is_removed():
    assert not (ROOT / ".github" / "workflows" / "publish.yml").exists()


def test_releasing_docs_record_the_current_required_pr_checks():
    raw = (ROOT / "docs" / "RELEASING.md").read_text(encoding="utf-8")

    for check in (
        "test (3.10)",
        "test (3.11)",
        "test (3.12)",
        "Final wheel smoke test",
        "provider-neutral (ubuntu-latest)",
        "provider-neutral (macos-latest)",
        "provider-neutral (windows-latest)",
        "composite-action (ubuntu-latest)",
        "composite-action (macos-latest)",
        "composite-action (windows-latest)",
        "offline-bootstrap",
        "Analyze Python",
        "Review dependency changes",
        "cra-check",
    ):
        assert f"`{check}`" in raw

    assert "post-comment` job is deliberately not a merge gate" in raw
    assert "remote rulesets are active" in raw
