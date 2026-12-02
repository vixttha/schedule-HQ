# SHQ-STACK-FINDINGS-001 — Accepted architecture findings

**Disposition:** OWNER_ACCEPTED_ADVISORY · 2026-12-02. The owner explicitly accepted Stack's recommendations and authorized recording eight findings and three capability-dependent profiles on the Code-Stack branch only. This is advisory planning, not a change to the frozen design, technology adoption, implementation authorization, release, live capability proof or an engine-generated registry/receipt.

## Exact review basis

- Installation: Code Stack v0.0.3.4, aa141233d3099c04a5c53ac829aac34fa739bb0c; upstream source 4a94d861e99355f4bc6f809a4190a933b532c65b; 30/30 manifest package blobs/modes verified.
- Schedule HQ production: 7b4575b42008f71c4c3a014bc6f23c0f1f89793d (v0.0.0.3, 78 tracked files).
- Schedule HQ candidate: 5b3c8de58c558f37cf4b5caffb0640b99c058f68 (v0.0.0.4, 85 tracked files; PR #7 draft, unmerged).
- Provenistem: 96fad24017e52aba3271f4d847de1d91aeccba85; [docs/SHQ-MPD-001-r1.md](https://github.com/vixttha/schedule-HQ/blob/96fad24017e52aba3271f4d847de1d91aeccba85/docs/SHQ-MPD-001-r1.md), [docs/SHQ-TA-001-r1.md](https://github.com/vixttha/schedule-HQ/blob/96fad24017e52aba3271f4d847de1d91aeccba85/docs/SHQ-TA-001-r1.md), [docs/SHQ-ROADMAP-001-r1.md](https://github.com/vixttha/schedule-HQ/blob/96fad24017e52aba3271f4d847de1d91aeccba85/docs/SHQ-ROADMAP-001-r1.md). Preserve all 18 feature/idea identities, 105 requirements, 24 decisions, 18 contracts, 14 WPs, 22 proposed gates and 18 initial modules; R0–R5 approved for detailed planning only.
- Review method: installed Stack operating contract, complete committed inventory and scoped source inspection, same-agent Head → Worker → Validate → Internal Auditor → Head; no mechanical engine execution, target execution, fresh tests, independent external qualification or line-by-line defect audit. Historical CI is not new qualification. Source observations and advisory implications are separate. No private data or credentials. Code Stack NOTICE.md supplemental public installation permission remains proposed; no wider licensing clearance is asserted.

## Eight findings

### STACK-001 — Host capability gap

Priority: Critical. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Capability lookup consumes supplied declarations; productive preflight remains blocked and no live adapter is supplied.

Evidence: [src/schedule_hq/adapters/capabilities.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/adapters/capabilities.py) · [src/schedule_hq/session.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/session.py).

Recommendation: Discover actual supported host facilities and verified observations before implementing productive scheduled execution. Unknown capability stays unknown.

Proposed existing roadmap destination: R1/WP04; R5/WP14.

### STACK-002 — Authority is not enforcement

Priority: Critical. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Policy evaluates authenticated actor, fence, expected head and caller-asserted atomic support. It does not acquire a resource-side lease or prevent competing writers.

Evidence: [src/schedule_hq/policy/authority.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/policy/authority.py) · [src/schedule_hq/policy/intent.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/policy/intent.py) · [src/schedule_hq/policy/recovery.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/policy/recovery.py).

Recommendation: Retain same-agent five-step cycle; qualify exclusive resource-side control, stale-owner refusal and uncertain-effect recovery. Prompts, elapsed time, staggered schedules and role labels are not locks.

Proposed existing roadmap destination: R2/WP05–06; R5/WP14.

### STACK-003 — Persistence limitations

Priority: Critical. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Existing 8 MiB JSON reference is local, bounded and cooperative, not demonstrated shared durable state across invocations.

Evidence: [src/schedule_hq/history/store.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/history/store.py) · [docs/architecture/private-history.md](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/docs/architecture/private-history.md) · [src/schedule_hq/history/events.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/history/events.py).

Recommendation: Prefer Git-backed public-safe canonical state; require separately authorized private durable storage for private bindings/observations. Fail closed for affected capabilities if unavailable; no mandatory database.

Proposed existing roadmap destination: R2/WP05; R4/WP11; R5/WP14.

### STACK-004 — Legacy architecture coupling

Priority: High. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Fixed roles and cadence are embedded in existing v1 and separate offline session contracts, policy, receipt processing and installer.

Evidence: [config/schedule.json](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/config/schedule.json) · [src/schedule_hq/session.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/session.py) · [src/schedule_hq/contracts/validation.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/contracts/validation.py) · [src/schedule_hq/policy/scheduling.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/policy/scheduling.py) · [src/schedule_hq/policy/authority.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/policy/authority.py) · [src/schedule_hq/adoption.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/adoption.py).

Recommendation: Introduce a separately versioned modular contract and compatible module mapping; retain legacy preset and all inherited regressions. Do not rewrite qualified .4 or silently change old schemas.

Proposed existing roadmap destination: R1/WP03; R2/WP05–06.

### STACK-005 — Qualification trigger gap

Priority: High. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Existing ordinary workflows use checkpoint/main pushes and PRs targeting main; arbitrary future Ghost refs are not guaranteed to trigger applicable checks.

Evidence: [.github/workflows/verify-layout-plan.yml](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/.github/workflows/verify-layout-plan.yml) · [.github/workflows/evaluate-storage.yml](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/.github/workflows/evaluate-storage.yml).

Recommendation: Design and verify a bounded exact-candidate ordinary Ubuntu/Windows qualification path before Ghost promotion. No assumption of automatic triggers, no main push/merge, no paid or advanced qualification.

Proposed existing roadmap destination: R3/WP08/WP10; R5/WP14.

### STACK-006 — Agent discoverability

Priority: High. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Complete .4 tree has no root AGENTS.md or skills/ module tree; existing prompt library is fixed-role. This is an observed inventory gap relative to frozen architecture, not an independently reproduced bug.

Evidence: [WORKFLOW.md](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/WORKFLOW.md) · [TASKS.md](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/TASKS.md) · [docs/architecture/path-map.json](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/docs/architecture/path-map.json).

Recommendation: Prioritize Layer 2 entry point and Layer 3 reusable specialist skills in Layer 1 dedicated installation; no Layer 4 CLI or Layer 5 MCP adoption requirement. Preserve optional internal Python utilities.

Proposed existing roadmap destination: R1/WP02–03.

### STACK-007 — Historical versus live dependencies

Priority: Medium. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Existing locks record historic installation and verification pins, not every current live workspace head.

Evidence: [dependencies.json](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/dependencies.json) · [config/dependencies.lock.json](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/config/dependencies.lock.json).

Recommendation: Keep historical locks immutable as evidence; discover live compatibility independently at exact revisions, never silently upgrade, rewrite evidence or require optional peer tools.

Proposed existing roadmap destination: R1/WP04; R3/WP07.

### STACK-008 — Dashboard scope

Priority: Medium. Status: accepted advisory finding; remediation and qualification not authorized or performed.

Observed: Current views are generated static/offline information and explicitly lack live telemetry.

Evidence: [dashboard/index.html](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/dashboard/index.html) · [dashboard/execution-example.html](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/dashboard/execution-example.html) · [tools/generate_views.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/tools/generate_views.py) · [src/schedule_hq/evidence/history_report.py](https://github.com/vixttha/schedule-HQ/blob/5b3c8de58c558f37cf4b5caffb0640b99c058f68/src/schedule_hq/evidence/history_report.py).

Recommendation: Build canonical state and receipts first; consume derived views with missing/stale/unverified labels, privacy projection and evidence-based quality metrics. No mandatory hosted dashboard/backend.

Proposed existing roadmap destination: R4/WP11/WP13.

## Accepted stack disposition

KEEP: Python 3.12, JSON/JSON Schema, Git/GitHub, Markdown/skills, HTML/CSS/JavaScript, YAML/GitHub Actions, existing component boundaries, frozen design/architecture and R0–R5. PRIORITIZE: early actual host capability and one-lane/persistence feasibility. DEFER: SQLite, PostgreSQL, Supabase, TypeScript; no demonstrated need for Rust or Go. EXCLUDE as mandatory: new scheduler service, database, external coordinator, paid service, custom MCP or CLI adoption layer. AVOID: repository-wide restructure or replacing qualified legacy contracts. Recommendations do not adopt any new technology. Preserve the approved BNAI Layers 1–3 boundary and optional native VIB/standalone behavior.

Related accepted operating-profile advisory: [SHQ-STACK-PROFILES-001](SHQ-STACK-PROFILES-001.md). All finding priorities and WP mappings are advisory; no frozen architecture, work-package, acceptance or issue edits. No source/CI/registry/receipt/manifest changes.
