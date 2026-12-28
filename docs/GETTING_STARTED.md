# Getting started

This guide takes a first-time user from an installed ImpactPrism release to a
reviewable local result. The scanner is intentionally local and offline after
installation; it does not require an account, API key, or hosted service.

## 1. Install a verified release

ImpactPrism publishes its official wheel and source archive on GitHub Releases.
Download the files from [v0.4.8](https://github.com/bulltickr/impactprism/releases/tag/v0.4.8),
download `SHA256SUMS`, and verify the artifacts before installing:

```bash
sha256sum -c SHA256SUMS
python -m pip install ./impactprism-0.4.8-py3-none-any.whl
```

On Windows PowerShell, the equivalent checksum command is:

```powershell
Get-FileHash .\impactprism-0.4.8-py3-none-any.whl -Algorithm SHA256
```

Compare the displayed digest with the matching line in `SHA256SUMS`.

## 2. Check the local environment

Run the offline diagnostic before scanning a repository:

```bash
impactprism --version
impactprism doctor .
```

`doctor` distinguishes an unsupported runtime, missing local dependency, missing
manifest, and missing lockfile. A lockfile warning is useful context: the scan
can still run, but it may report `MISSING_LOCKFILE`.

## 3. Run the first scan

Start with the clean npm demo to see the successful path:

```bash
impactprism scan demo/clean-app \
  --report impactprism-reports/clean-report.json \
  --evidence impactprism-reports/clean-evidence.json
```

Then run the finding-bearing demo:

```bash
impactprism scan demo/npm-app \
  --report impactprism-reports/findings-report.json \
  --evidence impactprism-reports/findings-evidence.json
```

The second command intentionally exits with code `1`. That is a useful result,
not a command failure: the report and evidence files are still written and
should contain a declared-unused dependency, a missing-lockfile signal, and an
undeclared import. Use `--json` when another tool will consume the canonical
scan report.

The same demos are available for Python and Go:

```bash
impactprism scan demo/python-clean
impactprism scan demo/go-clean
```

## 4. Read the result in the right order

1. Check the exit code and `counts.total`.
2. Read each finding's `finding_type`, package, source locations, and rationale.
3. Check the observed manifest, lockfile, and source inputs in the report.
4. Open the evidence output and treat `REVIEW_REQUIRED` as a review queue, not
   as an automated compliance conclusion.
5. If the result is surprising, reproduce it with a minimal sanitized fixture
   before changing a rule.

ImpactPrism is not a CVE scanner and a clean result is limited to the supported
inputs and rules. Review [scope and limitations](../README.md#project-status-and-trust-boundaries)
before treating a result as release evidence.

## 5. Add it to CI

For GitHub Actions, use the pinned Action reference shown in
[action/README.md](../action/README.md). For other providers, copy one of the
provider-neutral examples in [docs/ci](ci/README.md). The portable contract is:

```bash
python scripts/ci.py verify
python scripts/ci.py build
```

The scanner itself remains the source of truth; the GitHub Action is an adapter
that adds workflow outputs such as SARIF and artifact upload.

### Self-hosted and boundary checklist

Before copying the workflow to a self-hosted runner, run `impactprism doctor .`
and confirm Python `3.10+`, the declared package artifacts, and the required
manifest are available. The supported scan ecosystems are npm, Python, and Go;
an absent lockfile is reported as context (`MISSING_LOCKFILE`), not silently
treated as a clean dependency state. A malformed supported manifest produces a
scanner diagnostic and exit code `2`.

Managed Action bootstrap may need package-index access to install Python
dependencies. Use the Action's `offline` installation mode with a pre-staged
wheelhouse when the runner cannot reach an index. Analysis itself remains
offline after dependencies are available. The Node24-based Dependency Review
Action requires Actions Runner `v2.327.1+`; GitHub-hosted `ubuntu-latest` is
the repository's reference runner. See [CI portability](CI_PORTABILITY.md) and
the [dependency policy](DEPENDENCY_POLICY.md) before enabling a private runner.

### Consuming results in automation

Use the exit code as the first CI signal: `0` means no supported findings,
`1` means findings were emitted, and `2` means the repository could not be
scanned or a scanner diagnostic made the result unavailable. These codes are
signals about the supported checks, not certification or compliance results.

For a machine consumer, keep the canonical report and evidence pack as files
and optionally mirror the report to stdout:

```bash
impactprism scan . \
  --report impactprism-reports/report.json \
  --evidence impactprism-reports/evidence.json \
  --json > impactprism-reports/stdout.json
```

Consumers should read `finding_id`, `finding_type`, package, locations,
`counts`, `scope`, and `policy` from the report. The stable schemas and
compatibility rules are in [Output contract](OUTPUT_CONTRACT.md). SARIF is an
Action output for code-scanning integrations; use the pinned example in
[`action/README.md`](../action/README.md) when GitHub Code Scanning ingestion
is required.

## 6. If the result looks wrong

Do not paste a private repository or complete proprietary lockfile into an
issue. Follow [SUPPORT.md](../SUPPORT.md), reduce the case to the smallest
sanitized manifest, lockfile, and source-import shape, and include the exact
ImpactPrism version and command. Contributors can use
[Adding sanitized fixtures](ADDING_FIXTURES.md) to turn that reproduction into
a durable regression test.
