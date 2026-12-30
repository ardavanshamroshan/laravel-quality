---
name: laravel-quality-migrate
description: Plan or carry out a staged Laravel interface migration and verify functional parity, such as adding an API alongside Blade or Livewire. Excludes routine database migrations.
license: MIT
---

# Migrate Laravel workflows incrementally

Apply the [Livewire checks](references/livewire-4.md) whenever the workflow reaches a Livewire component, Blade binding, JS integration or shared operation with a Livewire caller. Include modular and view-based components. Compare `livewire/livewire` lock and installed evidence where available. Reserve v4 behavior for a verified 4.x build or explicit target. Skip unrelated work. Include open tabs, draft preservation, validation errors and retries in parity checks. Distinguish Livewire actions from external API contracts.

Use for interface or consumer replacement, including web to API. Begin with the requested destination and authorized phase. Planning and parity review are read-only. Implementation covers requested application code and isolated parity tests. Live traffic, service settings, deployments and changes to shared data belong to a separate operations task. Describe rollout requirements in the report only.

Separate the required public contract from the proposed internal design. For a material boundary change, use the [boundary decision](references/parity.md#choose-the-boundary) before sequencing work. Challenge unnecessary constraints while honoring the requested destination.

1. Build the [capability and parity matrix](references/parity.md) from the actual code. Trace each caller, effective actor, scope, state change and observable effect. Separate missing capabilities from deliberately different transport behavior.
2. Reuse existing operations within the same process. Share business decisions where they are identical. Retain interface-specific input and presentation. Avoid introducing an API, new identity package, service boundary or module layout unless the target requires it.
3. For an authorized implementation, change one independently verifiable path at a time. Verify both the new path and the previous caller. Keep each parity change reviewable apart from formatting or cleanup. Record the synthetic fixture, execution mode, non-sensitive isolation summary and exclusions for each result. Check stale edits, retries and rollback where relevant.
4. Report matrix coverage, differences, unresolved decisions, test evidence and recovery path. A successful test count cannot establish parity for untested operations. Identify any prerequisites for retiring the old interface. Never change which interface is live during this workflow.

When relocating or retiring code, inventory the affected source and destination trees before and after each batch, including directories absent from Git. Check stale namespaces, registrations, views, assets and dynamically resolved consumers. Report empty leaves and recursively empty parents separately. Remove only verified leftovers within authorized scope using empty-directory-only operations. Preserve hidden content, links, configured roots, retained compatibility paths and unrelated work. Rescan and report remaining candidates.

## Laravel quality rules

Understand the current design. Preserve required behavior. Solve the demonstrated problem where the responsibility already belongs, using the simplest suitable change. Verify the outcome. Leave effective code alone.

### Scope and decisions

Read the project instructions, nearby code, callers and tests. Match advice to supported versions. Apply the relevant checks within the requested scope. For report-only requests and plans, inspect source and supplied evidence, then reply in chat. Do not edit files, boot the app or run tests in these modes. Run safe checks only when the task permits execution.

Address confirmed in-scope problems first. Keep optional improvements separate and justify each by a remaining cost. Never impose services, repositories, interfaces, folder moves, route grouping or PHP attributes. Keep direct Eloquent for simple single-database CRUD. Reuse an existing owner or built-in facility before adding a dependency.

### Required checks

1. Trace actor, input, decision, persistence, effects and response. Use a Form Request for web/API controller input requiring validation. Pass validated values onward. Preserve authorization order, messages and error contracts. Input-free endpoints need no empty class. Keep native boundaries for Livewire, CLI and jobs.
2. Recognize fat controllers and God classes by mixed responsibilities and independent reasons to change. Keep HTTP coordination thin and give each shared business decision one owner. Size alone proves nothing.
3. Prevent N+1 queries. Trace lazy loads and explicit SQL in accessors, serializers, Blade and rendering loops. Measure query growth on representative collections when execution is in scope.
4. Check dead code, unused imports, injected dependencies and packages. Verify dynamic callers, discovery and configuration before removal. An empty search cannot justify uninstalling a package.
5. Preserve permissions and resource scope separately from validation. Limit writable and visible fields. Preserve applicable query binding, escaping, CSRF and session protections. Keep secrets and private data out of logs, reports and fixtures. Flag conflicts between observed behavior and required protection.
6. Preserve contracts, data integrity, concurrency and recovery. Bound external calls and large reads. Check timeout, retry and rollback behavior. Preserve shared migration history.

### Code craftsmanship

Use precise domain names, readable expressions and the project's formatter. Avoid narration, redundant PHPDoc, speculative wrappers and style churn. Keep concise comments for verified non-obvious reasons. Follow the project's comment language. Default to English for new or revised comments. Limit language sweeps to explicit requests. Preserve localized content, useful type information, licenses, directives and any text consumed by tooling or tests. Never infer authorship from style.

### Change control and proof

For edits, record the starting state including staged, unstaged and untracked changes. Preserve unrelated work and existing staging decisions. Separate presentation, deletion, refactoring, modernization and behavior changes. For large passes, use reviewable batches, compare against the starting snapshot and verify each batch. Avoid generated output and plan recovery before broad edits.

Confirm isolation before execution. Use disposable data and fake external effects. Check relevant success, failure, denial, stored state and side effects. Retain regression tests for confirmed fixes where feasible. Never weaken a test to get a green run.

Report proportionally. Cite evidence, changes or recommendations, and missing proof. For broad work include coverage, exclusions, baseline versus final results, remaining risks and actual Git or deployment status. Distinguish proposed checks from executed ones and skipped tests from excluded groups. Do not sum overlapping suites.
