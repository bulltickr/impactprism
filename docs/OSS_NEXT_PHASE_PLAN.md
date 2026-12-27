# ImpactPrism OSS next-phase plan

Status: planning baseline for the work immediately after the v0.4.8 release
line.

This is the public engineering plan. It covers the scanner, its contracts, the
Action, portable automation, documentation, and the project’s open-source
operating model. Private commercial strategy is intentionally not described
here; local-only material belongs under `.private/`, which is excluded by the
repository’s tracked `.gitignore`.

## Current execution checkpoint

The local maintenance candidate is committed on
`codex/alias-security-hardening`; the hardening baseline is `25fa3be`
(`Harden remediation and release governance`), followed by the roadmap/release
records, the stale-finding guard at `e26a6a7`, the runner-floor policy at
`72157fb`, CI-consumer guidance at `a3ba65f`, and self-hosted boundary guidance
at `b7e95b5`, with the current release checksum-upload fix at `1cbc754`. The branch
is pushed and tracked by draft PR #78. The previously verified local gate is 541
passing tests, provider-neutral conformance/correctness and
Action smoke checks, release metadata/artifact/checksum checks, an installed
wheel smoke test, and a clean `git diff --check`.

Completed locally in this work block: the overlapping action-pin updates and
strict full-SHA assertions, remediation path/symlink/rollback/fallback safety
coverage, current-scan validation for stale remediation findings (focused
remediation suite: 64 passed), public release-identity consistency checks,
documented required PR checks, immutable source-install guidance, and the
bounded quality-tool policy. The ten-case compatibility corpus remains a
pinned regression contract with `accuracy_claim: false`; its manifest contains
ten pinned GitHub repositories across npm, Python, and Go with commit/tree
SHAs, license evidence, expected outcomes, and digests, and existing tests
enforce that identity contract. The Dependency Review Action’s v2.327.1
minimum runner requirement is now documented and regression-checked against
its `ubuntu-latest` workflow.

The full suite was subsequently rerun in a temporary environment with the
source tree explicitly on `PYTHONPATH` and the required cached dependencies:
545 tests passed in 27.64 seconds before the support-matrix documentation
change. The checked-in `.venv` still points at a
removed Windows Store interpreter, so the temporary invocation is the
reproducible verification command for this work block.

The P4 support-matrix item is now implemented locally in
`docs/SUPPORT_MATRIX.md`, linked from the README, and regression-checked
against the package Python floor and CI matrix. It records the implemented
npm, Python, and Go manifest/lockfile inputs, provider-neutral CI entry points,
the Dependency Review runner floor, and explicit non-support boundaries. The
focused public-trust suite passed 19 tests and the full suite passed 546 tests
after this change.

The output-contract follow-up is also now explicit: `docs/OUTPUT_CONTRACT.md`
records SARIF 2.1.0 and CycloneDX 1.6 adapter versions, and a regression test
checks that every published JSON schema link exists and that format migrations
require fixtures, changelog, and migration notes. The focused public-trust
suite passed 20 tests and the full suite passed 547 tests after this follow-up.

The resulting branch also passed the provider-neutral release gate: `scripts/ci.py
verify` completed with 547 tests, six conformance cases, 21 governed
correctness cases, four demos, Action smoke, CI-example validation, and
sanitized reproduction validation/review. Release metadata, the existing
`dist/` artifacts, strict checksums, and `git diff --check` all passed for
v0.4.8. These were initially local results; the draft PR subsequently
reproduced the required CI gates remotely.

The security review then found and fixed an Action output-file boundary: a
newline in an `INPUT_*` path could previously be serialized as a second
`GITHUB_OUTPUT` record. The runner now emits newline-containing values with a
collision-checked delimiter, with a regression test covering the injection
shape. Focused Action/security tests passed 76 and the full suite passed 548.

The bounded quality gate now also includes a provider-neutral Python syntax
check for every checked-in `src`, `action`, and `scripts` entry point. It is
available as `python scripts/ci.py syntax` and runs first inside `verify`, with
documentation and regression coverage. The syntax gate passed, the focused
public-trust suite passed 21 tests, and the full suite passed 549 tests.

The local portion of the draft-first rehearsal is now recorded: the current
package passes the tag/version check for `v0.4.8`, rejects a mismatched tag,
passes exact wheel/sdist validation, and produces a strict `SHA256SUMS`
manifest. The workflow regression tests also verify draft creation,
`--verify-tag`, refusal to mutate a published release, and the ordered upload
then publish steps. The remaining rehearsal steps are remote-only: run the
workflow against a disposable tag, inspect the GitHub draft, verify the
attestation and uploaded compatibility assets, and confirm the immutable
published-release guard on a rerun.

The draft-first PR rehearsal is now externally verified at
`https://github.com/bulltickr/impactprism/pull/78`, head
`7e9b528795d084f3ff3ce5ef6c443e09057f0613`. Fresh CI, CodeQL, CRA check,
dependency review, and Action smoke all passed on this head. The CRA workflow
now never installs dependency metadata from the pull-request checkout: it uses
the base lock when present and falls back to the base `pyproject.toml` for old
base refs. The analyzer source comes from the base checkout, but third-party
dependencies remain executable CI inputs and are not a proof of scanner trust;
workflow-policy regression tests cover this boundary. The release workflow now
names `dist/SHA256SUMS` explicitly in its upload command, with release-workflow
regression coverage. The overlapping Dependabot PRs remain open and
untouched. No merge, ruleset change, tag, release, or buyer contact occurred.

The manual release workflow now fetches all tags and verifies that its checkout
commit exactly matches the requested tag before installing dependencies or
running release code; this is covered by release-workflow regression tests.

## Remote PR recheck

On 2026-12-27, GitHub access was restored and the repository was rechecked.
The remote `codex/alias-security-hardening` branch now points to
`7e9b528795d084f3ff3ce5ef6c443e09057f0613`, and draft PR #78 targets `main`
with that same head. The nine open Dependabot PRs remain
mergeable, but their existing check history is not a coordinated release
signal: #77 and #76 each show eight failed/cancelled checks, #75 and #65 each
show six, and #48 shows six. PRs #74, #66, #62, and #45 currently show no
failed or cancelled checks. The overlapping files remain CodeQL (#77/#76),
Scorecard plus SARIF (#75/#65), and shared workflow pins (#74/#66/#62/#45);
the local combined pin set and strict SHA tests should be reviewed as one
candidate rather than merged piecemeal. PR #78's fresh checks are all green;
no Dependabot PR was merged or closed.

The active ruleset audit also exposed an unfinished P0 control. The `main`
ruleset `Protect main through reviewed changes` is active and requires the
documented fourteen checks, stale-review dismissal, thread resolution,
squash-only merges, and non-fast-forward protection, but its live
`required_approving_review_count` is `0` and `require_code_owner_review` is
`false`. The active `Protect version tags` ruleset correctly blocks deletion
and non-fast-forward updates for `v*`. Repository settings were not changed;
the remaining governance action is to require at least one approval (and
decide whether Code Owner review is required) before the P0 exit gate can be
claimed.

## Decision

The next major chunk should be **release governance plus external validation**.

ImpactPrism already has a substantial technical foundation: offline scanning,
cross-ecosystem analysis for npm/Python/Go, structured findings, SBOM and SARIF
output, a provider-neutral Action, compatibility evidence, sanitized
reproduction intake, and a 551-test local verification gate. The highest-value
remaining work is therefore not another broad parser. It is proving that the
existing contract is trustworthy, repeatable, easy to adopt, and responsive to
real repository shapes.

This sequencing follows the maturity pattern used by adjacent projects: review
and reproducible releases first, a documented compatibility surface second, and
feature expansion only when external evidence identifies the need. The OpenSSF
[OSPS Baseline](https://baseline.openssf.org/) is a useful checklist for that
progression, while GitHub’s [artifact attestation
documentation](https://docs.github.com/en/actions/concepts/security/artifact-attestations)
describes the provenance model already used by the release workflow.

## Current baseline

### Already in good shape

- Local test and governed verification gates are comprehensive and green.
- The CLI and Action are usable without an account, API key, or source upload.
- Findings have stable identifiers, provenance, severity, confidence, and
  documented output schemas.
- npm, Python, and Go manifest/lockfile handling has a reviewed correctness
  corpus, including workspace, alias, dynamic, generated-source, and optional
  dependency boundaries.
- Release artifacts are built, checked, checksummed, and attested for future
  releases.
- Security policy, support routing, contribution guidance, public compatibility
  evidence, and sanitized reproduction review are present.
- CI, release, and Action dependencies are hash-locked; the CRA workflow uses
  only base-ref dependency metadata and never a PR-controlled requirements
  file. On the current hardening head, GitHub CI, CodeQL, CRA, and dependency
  review pass; Action smoke remains queued on its macOS jobs and is not claimed
  as green.

### Evidence gaps to close

- The live `main` and `v*` rulesets are active and protect branch/tag
  mechanics; `main` still has zero required approvals and no Code Owner review,
  so the review-strength exit gate is not complete.
- A public-documentation consistency pass is still needed: historical benchmark
  versions should be clearly labeled, and the root `package.json` must remain a
  clearly private repository marker rather than a second publishable package.
- The next release needs one end-to-end draft-first rehearsal on the current
  release workflow, including attestation verification and non-overwrite
  behavior.
- The ten-case external corpus gate is locally evidenced, but it is not a broad
  accuracy benchmark. Independent maintainer review and additional materially
  different shapes remain valuable before making any coverage claim.
- The first-five-minutes path can be made more explicit for CI users, JSON/SARIF
-  consumers, unsupported boundaries, and self-hosted runners. Exit-code,
  JSON/evidence-file, schema, and CLI-versus-Action SARIF guidance is now
  explicit, and the getting-started guide now documents supported ecosystems,
  `doctor`, missing-lockfile/scanner-error semantics, offline bootstrap, and
  the self-hosted runner floor.
- Maintainer capacity and external review are still thin; project maturity
  claims should remain conservative until independent users exercise the tool.

## Ordered work packages

### P0 — Complete repository governance

Owner actions and code-side work:

1. Merge the current dependency-analysis and CI hardening branch.
2. The active `main` ruleset already requires pull requests, stale-review
   dismissal, required green checks, resolved threads, squash-only merges, and
   non-fast-forward protection; increase its required approval count from zero
   when a second trusted reviewer is available.
3. The active `v*` tag ruleset already prevents deletion and force-updates.
4. Add or confirm a second reviewer/Code Owner for security-sensitive and
   release-workflow changes.
5. Keep the exact required-check names in the maintainer documentation.

Exit gate: a normal contribution cannot bypass review or green verification,
and release tags cannot be silently rewritten.

### P0.5 — Remove public metadata drift

Before the next release, reconcile every public version and release URL in
`README.md`, `action/README.md`, `docs/INSTALLING.md`,
`docs/RELEASING.md`, `docs/TRUST_AND_VERIFICATION.md`, compatibility reports,
the changelog, and package metadata. The root `package.json` is retained only
as a private npm ecosystem marker, is synchronized to the current version, and
must never be treated as a publishable Node package. Add a consistency test so a
future release cannot silently publish mixed version claims.

Exit gate: a clean search of tracked public files finds one intentional current
release identity, with older versions appearing only in historical changelog,
compatibility, or migration context.

### P1 — Rehearse and document release integrity

1. Run the release workflow against a disposable candidate tag.
2. Verify draft creation, exact artifact set, checksums, compatibility evidence,
   attestations, and final publication.
3. Verify a rerun against an already published tag fails without overwriting
   assets.
4. Add a short public release checklist to `docs/RELEASING.md` with the
   commands and URLs a maintainer must record.
5. Publish the next release only after the checklist has been exercised.

Exit gate: another maintainer can reproduce the release decision from the tag,
workflow run, assets, checksums, and attestation without private context.

### P2 — Build the external-validation loop

1. Grow the corpus from reviewed synthetic shapes toward at least ten
   externally sourced, sanitized or explicitly licensed repository shapes.
2. Record provenance, license, ecosystem, package manager, workspace shape,
   expected boundary, and review date for every case.
3. Promote every confirmed compatibility regression into a minimal public
   fixture before changing the parser or resolver.
4. Keep false positives, false negatives, unresolved imports, and unsupported
   boundaries as separate measures.
5. Attach versioned compatibility results to releases and explain changes in
   plain language.

Do not turn a clean scan of a small corpus into an accuracy or compliance
claim. The public compatibility report must continue to state what it does and
does not demonstrate.

Exit gate: the project can show repeatable evidence across materially different
repository shapes and can explain the limits of that evidence.

### P3 — Make adoption and support self-service

1. Refine the README and getting-started path around one clean scan, one
   finding, one GitHub Action example, and one interpretation guide.
2. Add copyable provider-neutral examples for GitHub-hosted, self-hosted,
   GitLab, Azure, and Jenkins-style runners.
3. Add explicit JSON, SARIF, evidence-pack, delta, and SBOM consumption examples.
4. Improve diagnostics for unsupported monorepo roots, dynamic/generated code,
   missing lockfiles, and unresolved imports.
5. Make the compatibility matrix generated from the governed corpus, rather
   than maintaining overlapping hand-written lists.
6. Invite external maintainers to review wording and findings using the public
   sanitized reproduction contract.

Exit gate: an outside maintainer can install, scan, interpret, and report a
compatibility issue without a private briefing.

### P4 — Stabilize the public contract before expansion

1. Define the compatibility and deprecation policy for report, evidence, delta,
   diagnostic, SARIF, and SBOM schemas.
2. Add contract tests for additive changes and clear migration notes for any
   breaking change.
3. Publish an explicit support matrix for Python versions, manifest formats,
   lockfile formats, and CI entry points.
4. Review the threat model and privacy statements against the actual code and
   workflows.
5. Consider machine-readable posture metadata only after the repository
   governance and release evidence are complete; Security Insights and OSPS
   controls are useful references, not badges to claim prematurely.

Exit gate: users can safely automate against the outputs and understand the
support boundary before upgrading.

### P4.5 — Add a bounded quality and portability gate

The current suite is strong, but the repository does not yet have a dedicated
lint/type/coverage/property-testing policy. Decide deliberately, rather than
adding tools for badges alone:

- add a lightweight formatter/linter gate for changed Python code;
- choose a modest type-checking boundary or document why it is not yet useful;
- publish coverage as a trend signal, never as an accuracy claim;
- add parser/property tests for malformed manifests, hostile imports, oversized
  files, and deep directory structures covered by the threat model;
- add at least one native Windows or macOS smoke path in addition to Ubuntu
  CI, while preserving provider-neutral examples.

Exit gate: quality checks catch a distinct class of regressions, have bounded
runtime, and are documented as engineering signals rather than guarantees.

### P5 — Choose the next technical depth from evidence

Only after P0–P4 should the project choose one primary engineering bet. Rank
options by external demand, reduction in unresolved findings, correctness
evidence, and maintenance cost:

- deeper static resolution for a repeatedly observed bundler or workspace;
- richer lockfile-aware provenance and transitive impact explanations;
- baseline/delta governance for recurring scans;
- policy-as-code improvements;
- another ecosystem only when it has a clear evidence and maintainer owner.

Do not pursue all options concurrently and do not add an ecosystem merely to
make the project look broader.

## Release-readiness gates before monetization work

Monetization discussions should start after these OSS gates are true:

- the `main` and `v*` rulesets are active;
- one draft-first release has been rehearsed and independently verified;
- future artifacts have checksums and attestations;
- the external compatibility corpus has at least ten reviewed shapes;
- the first-five-minutes path and provider-neutral examples are complete;
- output schemas and support boundaries are versioned and documented;
- at least one additional maintainer or reviewer can run the release and triage
  flow;
- no known high-severity CI or release-integrity issue is unresolved.

These gates protect the OSS project from using private product pressure to hide
unfinished public reliability work.

## Explicit non-goals for this phase

- Do not add PyPI solely for legitimacy; GitHub releases remain a deliberate
  distribution choice.
- Do not add telemetry, a hosted dependency, source upload, or an account
  requirement to the scanner.
- Do not claim broad accuracy, certification, legal compliance, or vulnerability
  coverage from the current corpus.
- Do not add every ecosystem before the existing provenance and review model is
  strong.
- Do not place pricing, customer names, sales material, or private product
  strategy in this repository.

## Repository organization

Public OSS planning and evidence belong in `docs/`, with the durable project
contracts kept beside the code and tests. Local-only snapshots, research,
administrative exports, and commercial planning belong under `.private/`.
That directory is now explicitly ignored in the tracked `.gitignore`; it must
never be included in source distributions, release assets, public issues, or
pull requests.

The existing `docs/ROADMAP.md` remains the short public index. This document is
the detailed execution plan and should be updated when a work-package exit gate
changes.
