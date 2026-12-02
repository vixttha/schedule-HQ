# SHQ-TA-001 — Technical Architecture, Revision 1

**OWNER APPROVED / FROZEN ARCHITECTURE DIRECTION** · 2026-12-02. Owner approved all 24 architectural decisions, 18 technical contracts, 14 work packages, 22 proposed qualification gates and 18 initial responsibility modules. Authority limited to recording this architecture and preparing roadmap/issue reconciliation for separate review. No product implementation, activation, provisioning, merge, release, new version assignment or advanced qualification. Technical interface/schema and exact acceptance specifications remain future bounded design work. Do not treat this record as a runtime permission.

## Exact basis

- Product design SHQ-MPD-001 r1: bb0dd012a971babb14a13562fc1c16485bed686c, document docs/SHQ-MPD-001-r1.md, blob 0c4dc12c853d080a651f9afcea8fa5fc783829d1. Preserve all 18 feature and 18 idea records, 105 requirement entries and historical evidence byte-for-byte.
- Product main/freeze .3: 7b4575b42008f71c4c3a014bc6f23c0f1f89793d.
- .4 offline candidate: 5b3c8de58c558f37cf4b5caffb0640b99c058f68; PR #7 draft/unmerged; prior prospective merge 893d1a656e689f6274f47fbb1afc0970651b6e17.
- BNAI reference: 6a8be841910a2b957907dd969f6ff5c6420dafd1; Layers 1–3 and WORKFLOW.md, persistent state and continuity guides.
- Native VIB Head: 8bbc4c676a9260fbb9d4c9195131e4739df344ba. No phase/claim changes authorized.

## System design

Schedule HQ is branch-native guidance, modules, persistent state and validation contracts, not another scheduling service or agent harness. Existing host supplies actual scheduling, agent execution and repository access. Owner → compatible agent → intelligent configuration → composable modules → scheduled tasks and adaptive assignment → verified exclusive lane with same-agent Head → Worker → Validate → Internal Auditor → Head → native compatible VIB or standalone version flow → durable Ghost/evidence state → derived dashboard and portable owner-controlled handoff. Assignment is separate from authorization. Read-only assistance can coexist with interactive coding; no competing writers. Ownership changes only after completed or safely recovered transactions; no mid-cycle delegation.

Layer 1: dedicated persistent installation branch, installation/source/target/schema binding, configuration, module and state records, tests and evidence. Layer 2: discoverable AGENTS entry, WORKFLOW, authority, operating procedures, onboarding, activation, recovery and handoff. Layer 3: primary discovery skill and reusable specialist skills/modules; packaging is optional host-specific distribution. No new Layer 4 CLI or Layer 5 MCP adoption requirement; existing internal Python utilities retained. Stack: Python, JSON, JSON Schema, Markdown, YAML, HTML/CSS/JavaScript, Git/GitHub, existing scheduling hosts. No mandatory database, dedicated App, coordinator, paid service, custom MCP, local install or account-wide setting. SQL/Supabase optional, not adopted.

Logical target layout (not permission to move files): Schedule-HQ dedicated adopter branch with AGENTS.md, README.md, WORKFLOW.md, installation.json, config/, modules/, skills/, state/, ghosts/, evidence/, schemas/, src/schedule_hq/, dashboard/, tests/, docs/, tools/. Package/source and adopter-owned state distinct; no foreign adopter records. Existing path compatibility required.

## 24 architectural decisions

- AD-01 — BNAI Layers 1–3 only
- AD-02 — Retain existing Python and document-based stack
- AD-03 — Repository-native persistence preferred
- AD-04 — No mandatory external infrastructure
- AD-05 — Modules independent of task identities
- AD-06 — Configurable host-limited task counts
- AD-07 — Manual, rule-based and intelligent assignment
- AD-08 — Dynamic logical responsibilities without unnecessary scheduler edits
- AD-09 — Same-agent five-step transaction
- AD-10 — One verified engineering mutation lane
- AD-11 — Explicit ownership transfer
- AD-12 — Fail closed on uncertain authority or state
- AD-13 — Optional native VIB integration
- AD-14 — Minimal standalone version flow
- AD-15 — Cumulative Ghost Version lifecycle
- AD-16 — Preserve failed and qualified candidate history
- AD-17 — Authorized issue and draft PR management
- AD-18 — No scheduled production integration
- AD-19 — Evidence-bound session completion
- AD-20 — Original-conversation reporting
- AD-21 — Public/private state separation
- AD-22 — Derived portable dashboard
- AD-23 — Evidence-based quality intelligence
- AD-24 — Historical compatibility and regression preservation

## 18 initial built-in modules

- Engineering: Implementation; Debugging; Refactoring; Architecture review.
- Quality: Regression testing; Compatibility testing; Security review; Engineering audit; Quality assessment.
- Knowledge: Technology research; Dependency analysis; Documentation; Requirements analysis.
- Management: Issue management; Draft PR management; Version management; Session recovery; Progress reporting.

Module definition: stable ID/revision, purpose, instructions, inputs/outputs, capabilities, permitted effects, dependencies and qualification. Custom modules and reusable presets follow the same checks; instructions are not permission. A task carries an approved set of eligible modules, not a fixed role. Configurable task count/cadence constrained by actual host entitlement. Five-task legacy configuration stays a preset. Manual, rule-based and intelligent selection; deterministic validator rejects incompatible or unauthorized proposals. Reassign logical work at wake-up from verified state, rather than constantly editing host tasks. Do not infer capability or entitlement from theoretical combinations.

## 18 technical contracts

| ID | Contract | Design boundary |
| --- | --- | --- |
| TC-01 | Installation identity and portability | Pinned source/target identity, package/schema bindings and approved migration; mismatch blocks. |
| TC-02 | Module definition and customization | Stable revisioned module ID, purpose, instructions, inputs/outputs, dependencies, capabilities, allowed effects and qualification; custom modules never grant authority. |
| TC-03 | Task composition and compatibility | Validated module combinations, task slots, cadence and host limits; preserve legacy preset and reject unsupported combinations. |
| TC-04 | Session configuration and owner approval | Exact profile and authorized goals, version/issue/path scope, permitted effects, stop/resource bounds and conversation binding; no activation by proposal. |
| TC-05 | Host capability discovery | Read actual verified capabilities, evidence and unknowns; expose unsupported capabilities rather than assume access. |
| TC-06 | Exclusive ownership and authority | One verified actor, transaction, ownership generation, expected revision and pending effect; no prompt/time-as-lock or stale takeover. |
| TC-07 | Mandatory five-step transaction | Head → Worker → Validate → Internal Auditor → Head in the same agent; phase exit evidence and no delegation or competing implementations. |
| TC-08 | Adaptive assignments and dependencies | Manual, rule-based and intelligent proposals validated against approved modules, dependencies, priorities and current evidence. |
| TC-09 | Persistent state and revision guards | Repository-preferred public-safe state, private durable state only where authorized; canonical responsibility, expected revision and replay guards. |
| TC-10 | Interruption and uncertain-effect recovery | Durable intent, observed actual outcome, no blind retry; resume same verified transaction or stop on ambiguity. |
| TC-11 | Native VIB and standalone version flow | Discover native compatibility and use installed VIB contract when supported; standalone when absent, block incompatible/unverified installation. |
| TC-12 | Ghost identity, lineage and publication | Unique unofficial ID, intended version, session, baseline, predecessor, exact candidate, evidence, failed attempts and last qualified recovery point. |
| TC-13 | Issues and draft PR side effects | Authorized issue/PR relationships, duplicate checks, scoped draft creation/update and observed effects through single lane; no official closure/integration. |
| TC-14 | Qualification and exact evidence | Applicable ordinary free public Ubuntu/Windows checks, pinned input/run/attempt/job, inherited regressions and explicit failed/missing evidence. |
| TC-15 | Reporting, delivery and deduplication | Material fingerprints, confirmed original-conversation delivery or UNKNOWN, configurable detail and critical alerts. |
| TC-16 | Dashboard and quality measurements | Derived views, actual timestamps, revision-bound observations, comparable quality measures and missing/stale labels. |
| TC-17 | Portable agent handoff | Bind installation/target/contract/authority, pending effects, phase and exact recovery point; verify compatibility and transfer between safe transactions. |
| TC-18 | Privacy, lifecycle and compatibility | Owner-approved lifecycle, pause/stop/recovery, privacy separation, resource safeguards and preservation of historical formats and evidence. |

Each contract requires later precise input/output, authority, failure and qualification specification. These boundaries do not assert implementation.

## State, authority and continuity

Logical records: installation, module, preset, session profile, task binding, assignment, transaction, work queue, Ghost record, evidence receipt, delivery cursor, handoff. Combine related records as appropriate; no twelve mandatory stores. Git/compact JSON preferred for public-safe canonical state and exact revisions. Private host state (raw task/chat IDs, private prompts, sensitive observations, actual delivery acknowledgments) only in an authorized durable private facility. No publication of raw identifiers/credentials/private data. If unavailable, affected functionality blocked/degraded. Existing bounded private JSON history reference is not distributed storage; ephemeral runner disk is not durable across invocations. One canonical authority per responsibility; dashboard derived.

Use verified resource-side revision guards and serialization where supported. Persist actor/transaction, expected revision, ownership generation and pending effect. Recheck before every side effect. A prompt, stagger, expiry or label is not a lock; check-then-write not atomic. Record intent, execute one bounded side effect, read back, reconcile; candidate commits, state refs, issues and PRs are separate resources, not one atomic transaction. Never blind retry or overwrite ambiguous effects. Without verified ownership/permissions/persistence, productive writes blocked; authorized read-only work only. Actual host scheduler identity, model/effort readback, per-role enforcement, durable private state, delivery and shutdown remain unqualified.

## VIB and standalone

Discover read-only at pinned revision. Native compatible VIB owns official issue/version/phase flow; Schedule HQ stores references and Ghost session state, not duplicate canonical numbering. Native writes require explicit scope and its contract; never assume compatible VIB authorizes scheduled progression of official versions. Absent VIB: minimal standalone transaction/version flow under identical one-lane rules. Present incompatible/unverified VIB: block and request explicit resolution, never silently bypass. Other optional tools: Provenistem (ideas/features), Veraphify (verification relationships), Code Stack (technology discovery), README HQ (documentation), Lydite Test Vault (testing evidence), compatible BNAI tools; no auto-install, upgrade or cross-branch write.

## Ghost Version design (SHQ-GVMS-001 direction)

Unofficial revision-bound candidate across approved planned versions, not an official release. Separate intended version, session and unique monotonic non-reused Ghost identity; example v0.0.3.1-ghost.S001.0001 is illustrative, final grammar supports arbitrary project version schemes and remains separately specified. Record exact baseline, commit, predecessor, requirements, issue/PR links, changed paths, qualification, limitations and recovery disposition. Working → pending qualification → failed or qualified Ghost; owner accepted and abandoned are separate dispositions. Never mark failed candidate qualified; retain failure evidence and separate last-qualified pointer; new identity after recovery, no empty idle version. Prefer one isolated working branch per active session; ensure qualified and failed commit reachability with durable Git references, additional recovery refs only if necessary/authorized. Exact SHA alone is not a retention guarantee. No rewrite, automatic integration, tag, release, main push/merge or official closure. Ghost acceptance does not authorize integration. Return agent compares, audits, debugs, tests and reconciles all candidates; owner can accept/reject/selectively recover.

## Session operation, reports and quality

Lifecycle proposed → approved → preflight → active → reconciling → completed/paused/blocked/stopped → handoff. Recover actual installation, authority, phase and uncertain effects at each invocation, select eligible work, record material progress and next action. Completion of scheduler invocation is not engineering completion or accepted version. Operating modes: active assistance, unattended engineering, completion-driven, time-bounded, ongoing quality, research/planning, maintenance, custom. Owner selects cadence, scope, resource bounds and stop condition. No arbitrary cutoff for completion-driven work; verified final discovery, qualification, durable disposition and actual shutdown or explicit inability. Pause/resume/emergency stop must settle or report in-flight work. One concise proposal before activation, no repeated questions about known details. Return agent reviews and continues from exact preserved state.

Dashboard consumes same evidence as reporting, optional portable HTML/CSS/JS, no mandatory backend. Views: overview, tasks, modules, sessions, Ghost Versions, issues/PRs, tests, evidence, quality, settings. Actual timestamps and material-change deduplication, confirmed delivery distinct from attempts, critical alerts not suppressed, label missing/stale data. Quality: acceptance coverage, regression trends, rework, audit misses, scope, reproducibility, human acceptance and net time saved; compare like-for-like, no invented score or presumed equivalence. Advanced qualification separately approved.

## Historical compatibility

Preserve config/schedule.json as legacy preset; compatible module mapping for prompts/roles; separate modular profile from session.py legacy profile; preserve policy/authority.py fixed-writer behavior while designing eligible ownership separately; extend intent without weakening recovery.py; retain bounded history/store.py reference; extend history/reconcile.py with configurable identities/cadence; reuse contracts and adapters; preserve adoption.py read-only pilot and add modular onboarding separately; extend dashboard derived views; preserve schemas/v1 and use approved new version for breaking changes; inherit all existing regression obligations. No historical test qualifies the new architecture automatically.

## 14 work packages

- WP-01 — Historical compatibility and baseline reconciliation
- WP-02 — Layer 1–3 installation and operating contract
- WP-03 — Modular definitions, presets and composition
- WP-04 — Project configuration and host capability discovery
- WP-05 — Persistent state, authority and recovery
- WP-06 — Session lifecycle and adaptive assignments
- WP-07 — Standalone and optional VIB version flow
- WP-08 — Ghost Version management and recovery
- WP-09 — Authorized issue and draft PR management
- WP-10 — Exact-revision qualification and engineering evidence
- WP-11 — Reporting, delivery and interactive handoff
- WP-12 — Advanced module customization and recommendations
- WP-13 — Dashboard and quality intelligence
- WP-14 — Authorized real-host adoption, compatibility and readiness

Stages I WP01–06, II WP07–11, III WP12–13, IV WP14. WP04 early host feasibility is essential; do not postpone until WP14. Package identifiers here are SHQ-TA-001 WP IDs, not historical issue #6 or incident #10 P IDs.

## Feature traceability

| Feature | Primary packages |
| --- | --- |
| FEAT-000001 | WP03, WP12 |
| FEAT-000002 | WP05, WP06 |
| FEAT-000003 | WP11 |
| FEAT-000004 | WP10 |
| FEAT-000005 | WP11 |
| FEAT-000006 | WP13 |
| FEAT-000007 | WP10, WP14 |
| FEAT-000008 | WP04, WP07 |
| FEAT-000009 | WP02, WP04 |
| FEAT-000010 | WP06 |
| FEAT-000011 | WP05 |
| FEAT-000012 | WP06, WP12 |
| FEAT-000013 | WP03, WP06 |
| FEAT-000014 | WP08 |
| FEAT-000015 | WP11 |
| FEAT-000016 | WP13 |
| FEAT-000017 | WP09 |
| FEAT-000018 | WP02, WP04, WP12 |

All 105 existing requirement entries remain inherited; detailed line-by-line implementation acceptance mapping to be specified, not claimed complete.

## 22 proposed qualification gates (all NOT RUN for this architecture)

- Q-01 — Fresh installation and agent discovery
- Q-02 — Legacy preset and historical regression compatibility
- Q-03 — Valid modular combinations and invalid combination rejection
- Q-04 — Host capability and activation readback
- Q-05 — Owner authorization and denied-scope handling
- Q-06 — Single-lane contention and stale-owner rejection
- Q-07 — Same-agent five-step workflow
- Q-08 — Interrupted invocation and uncertain-effect recovery
- Q-09 — Adaptive assignment without authority escalation
- Q-10 — Standalone engineering operation
- Q-11 — Native compatible VIB integration
- Q-12 — Incompatible VIB detection without silent bypass
- Q-13 — Cumulative multi-version Ghost development
- Q-14 — Failed-candidate preservation and selective recovery
- Q-15 — Authorized issue and draft PR management
- Q-16 — Exact-revision ordinary Ubuntu/Windows qualification
- Q-17 — Actual same-conversation reporting and duplicate suppression
- Q-18 — Pause, resume, emergency stop and completion
- Q-19 — Interactive agent handoff and reconciliation
- Q-20 — Privacy and protected-ref preservation
- Q-21 — Portable configurations and rename/transfer handling
- Q-22 — Evidence-based dashboard and quality reporting

Offline structure and ordinary regressions separate from actual host behavior, independent adoption and advanced qualification. Productive unattended execution and advanced qualification require separate owner authority. Use smallest feasible qualification; no mandatory extra infrastructure. Preserve exact evidence and report unavailable controls as BLOCKED/UNVERIFIED, not PASS. Same-agent Internal Auditor is not independent.

## Disposition

Frozen architecture direction only. Roadmap/issue reconciliation proposed separately in docs/SHQ-ROADMAP-001-r1.md. No implementation, scope assignment, activation, provisioning, merge or release.
