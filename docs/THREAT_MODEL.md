# Threat model

## Assets

- Source repository confidentiality
- Integrity of generated evidence and SBOM artifacts
- Correctness of CI gate decisions
- Developer workstation and CI runner safety

## Relevant threats

- Malformed manifests or lockfiles causing crashes or false clean results
- Oversized or deeply nested files causing resource exhaustion
- Path traversal through Action output paths or remediation patches
- Generated reports accidentally embedding source contents
- A parser silently ignoring unsupported syntax
- A remediation failure leaving a partially modified repository
- A misleading CRA mapping being interpreted as legal certification

## Controls

- Bounded scanners and controlled parse errors
- Path containment checks
- Deterministic finding IDs and provenance fields
- Explicit scanner-error findings
- Non-executing static resolution parsing for package, TypeScript, and literal
  bundler-alias metadata
- Validated CycloneDX output
- SARIF and evidence generated from normalized findings
- GitHub output-file values use the runner’s delimiter form when an internal
  path contains newlines, preventing an input value from creating additional
  step-output records ([GitHub workflow command reference](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands))
- Plan-only remediation by default and rollback on apply failure
- Legal-scope disclaimers in evidence output

## Maintainer review notes

- CLI remediation is plan-only by default. Apply targets are confined to the
  selected repository; traversal and symlink components are rejected before
  mutation or rollback.
- Remediation subprocesses use argument arrays with `shell=False`, bounded
  timeouts, npm-family `--ignore-scripts`, and explicit offline/registry
  settings. A package-manager process is allowed to change more than the
  known manifest and root lockfiles; those side effects are not transactional.
- Deterministic lockfile fallbacks carry explicit synthetic provenance. Apply
  refuses synthetic versions or integrity values; dry-run output can still be
  reviewed.
- The CRA workflow runs analyzer code from the pull-request base checkout and
  scans the pull-request tree with a read-only job. Dependency metadata is
  never copied from the pull request: the base lock is used when present, with
  older base refs falling back to their own `pyproject.toml` dependencies.
  The PR checkout is rejected if it contains symlinks, so a PR cannot redirect
  source reads into the adjacent base checkout or runner filesystem. Those
  third-party packages are executable CI inputs and are not themselves a proof
  of scanner trust; this boundary protects analyzer provenance, not the package
  installation runtime. Evidence remains untrusted content, is bounded before
  artifact/comment use, and can affect comment presentation; posting uses a
  separate narrowly scoped comment job.
- Release publication is isolated to a manual workflow with tag validation,
  checksums, attestations, immutable action pins, and job-scoped write
  permissions.

## Out of scope

ImpactPrism does not currently prove runtime reachability, detect every build
artifact, scan vulnerabilities, or determine legal applicability. Those limits
must remain visible in documentation and machine-readable diagnostics.
