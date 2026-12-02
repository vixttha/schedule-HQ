# Adopt Schedule HQ (read-only first)

Use Python 3.12 and Git. Clone this project at an approved exact SHA and clone the authorized target repository separately. Create a dedicated target branch named schedule-hq. Verify the numeric target repository ID in authenticated GitHub metadata. No license or permission is implied by the installer. Use credential-free HTTPS origin (no token embedded in URL). The checkout must be clean and exclusively controlled locally.

From the Schedule HQ source checkout, run:

```sh
python tools/adopt.py install --checkout /path/to/target --repository OWNER/REPO --repository-id 123 --timezone Etc/UTC
python tools/adopt.py verify --checkout /path/to/target --repository OWNER/REPO --repository-id 123 --timezone Etc/UTC
```

Replace placeholders with verified target values. The installer writes only .schedule-hq/ on the dedicated local branch, without commits, network calls, activation or GitHub workflow files. All five standalone prompts are explicitly read-only in this pilot. No automatic task creation. Inspect the prompts and UTC schedule, then manually bind authorized tasks to the existing conversation. The reporting timezone is separate from nominal UTC slots; custom cadence is only a proposed host schedule, not a change to the frozen v1 reconciliation engine. Use --minutes with a JSON map of all five offsets and --release-hours (2,3,4,6,8,12,24) to generate alternative cadence; reconciliation of custom slots remains unqualified. Windows may require trusted IANA timezone data for non-UTC reporting; UTC needs no external dependency.

Before uninstall, pause/remove any live host tasks manually. Re-run the same source SHA and configuration with action uninstall (dry run), then uninstall --apply to rename the verified directory to .schedule-hq-removed. Modified or extra files, wrong branch/origin, symlinks, junctions and existing backup block removal. No automatic deletion or Git reset. Restore by moving the verified backup back after review. Never commit private receipts, credentials, conversation IDs or task IDs. This local cooperative checkout procedure is not hostile filesystem protection or authenticated remote identity verification. The host cannot be inferred from a generated prompt.

## Qualification boundary

The public-runner pilot installs into a separate local clone of this exact public repository revision, verifies origin locator and branch, checks dry-run rollback and moves the verified bundle to a backup without changing tracked files or pushing a ref. This is an isolated checkout, not an independently adopted second remote repository. No host-side credential scope, delivery, or independent review is inferred from these tests.

Bundle checksums detect accidental drift and verify local bytes against the regenerated pinned source; they are not signatures or proof of host permission. The installer rejects extra files, changed manifest data, credentials embedded in origin, and interrupted local installation leaves the original checkout unchanged. No host task or private conversation identifier is stored by the bundle.


## Completion-driven session profile (incident recovery P01–P03)

This is a **separate private profile**, not an enabled template or a new
authority grant. The original read-only installer, canonical v1 configuration,
generated views, and v1 receipt readers retain their existing semantics.
A session profile explicitly describes five hourly responsibilities (stable
role IDs development, handoff, audit, verification, release; display purposes
Issue Resolution, Bug Hunter, Engineering Auditor, Testing and Qualification,
Ghost Version Manager). Task 01 alone has conditional engineering authority;
the other four are read-only. Read-only mode gives all five read-only authority.

Example synthetic private profile (replace placeholders with verified facts
and keep real session/task/conversation identifiers outside public Git):

```json
{
  "schema_version": 1,
  "profile_kind": "completion-driven",
  "session_id": "fixture-session",
  "repository": "fixture/test-repo",
  "repository_id": 123,
  "baseline_sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "report_timezone": "Etc/UTC",
  "mode": "engineering",
  "conversation_binding": "fixture-conversation",
  "model": "fixture-model",
  "reasoning_effort": "medium",
  "scope": {"issues": [7], "paths": ["src/example.py"], "new_confirmed_defects": false},
  "tasks": [
    {"role": "development", "authority": "write-if-authorized", "first_slot": "2026-12-02T02:42:17Z", "interval_hours": 1},
    {"role": "handoff", "authority": "read-only", "first_slot": "2026-12-02T02:42:17Z", "interval_hours": 1},
    {"role": "audit", "authority": "read-only", "first_slot": "2026-12-02T02:42:17Z", "interval_hours": 1},
    {"role": "verification", "authority": "read-only", "first_slot": "2026-12-02T02:42:17Z", "interval_hours": 1},
    {"role": "release", "authority": "read-only", "first_slot": "2026-12-02T02:42:17Z", "interval_hours": 1}
  ]
}
```

Inspect a profile offline:

```sh
python tools/session_preflight.py /private/path/session.json
```

Exit 1 means BLOCKED (offline input does not authenticate the host);
exit 2 means invalid or unavailable input. No task is created, activated or
modified. The output contains only disposition codes, never private IDs.

The Python session preflight accepts independently verified readback from a
trusted caller: authenticated repository locator/ID, exact baseline, approval
digest bound to the full profile, and five staged-disabled task records
with unique host IDs, role/authority, exact hourly anchor, existing-conversation
binding, model and effort. It cannot derive owner approval or hard permissions
from a JSON assertion. Missing or conflicting facts fail closed. A matching
read-only readback can return READY_READ_ONLY (eligibility for separately
controlled activation, not host delivery or credential enforcement). Productive
engineering remains BLOCKED even with matching readback: actual writer fencing,
shared state, isolated credentials and an execution environment are not
implemented or qualified here. No prompt, digest, clock offset or synthetic
test can remove those blockers.

Session slot queries are half-open UTC windows up to seven days, with exact
per-role hourly anchors including seconds and supported fractional seconds.
This query bound is not a session cutoff. Host timestamp ingress accepts
explicit UTC offsets and up to six fractional digits, rejects unknown offsets
and excess precision, and normalizes without rounding. The original raw
observation belongs to private ingress. Session observations are scoped to the
session and stable repository ID; trusted callers must verify actual source
and association. Reconciliation distinguishes early/late start, terminal
host status, absent or unknown coverage, multiple attempts, conflicts and
stale observations. Scheduler COMPLETED is never an engineering PASS;
delivery is UNKNOWN without an actual acknowledgment. No queue, live
storage, lock, Ghost Version or shutdown adapter is supplied in this batch.
