---
name: laravel-quality-refactor
description: Restructure an existing Laravel or Livewire workflow while preserving behavior. Use for thin controllers, Form Requests, shared decisions, repeated queries and misplaced responsibilities.
license: MIT
---

# Refactor a Laravel workflow

Apply the [Livewire checks](references/livewire-4.md) whenever the workflow reaches a Livewire component, Blade binding, JS integration or shared operation with a Livewire caller. Include modular and view-based components. Compare `livewire/livewire` lock and installed evidence where available. Reserve v4 behavior for a verified 4.x build or explicit target. Skip unrelated work. Before moving fields, assess form ownership across actions and compare the smallest extraction with keeping the current validator. Preserve the component lifecycle, binding timing, state ownership and delegated validation before moving code.

Change structure while preserving required behavior. A request for a plan remains read-only. Use [design decisions](references/design.md) for responsibility, dependency and namespace choices. Consult the relevant [workflow checks](references/workflows.md) when touching Livewire forms, queries, integrations, jobs, caching or schema.

1. Trace one workflow and characterize its public outputs, database state and effects. Identify the actual reason to change. If behavior is already broken, isolate the defect and expected result before restructuring. Keep out-of-scope fixes separate.
2. For controller validation, reuse or extract a Form Request. Laravel resolves it before the method body. Compare prerequisite checks, permission timing, normalization, nested fields, validation bags, web redirects and JSON errors. Test invalid, denied and successful requests. Preserve custom precedence or explain a conflict before changing behavior.
3. Keep simple calls direct. For multi-step work with duplicated decisions, a controller receiving a Form Request and calling a focused service is often a good fit. Prefer an existing action, handler, domain method or other coherent owner. Pass the actor and validated values. Before consolidating similar calculations, characterize each caller independently. Check units, timing, precision and rounding, including cases where the policies should diverge. Avoid forwarding-only layers and never couple a reusable operation to an HTTP request.
4. Before optimizing, trace the value back to its writer. Verify which records, time and units count. Exercise a case where two possible sources disagree. Resolve repeated queries at the loading boundary. Compare one and many rows for both query growth and exact expected values, including ordering, keys and pagination.
5. Re-run behavior tests, review the final diff and explain which responsibility moved, why it moved there and which contracts stayed stable. Keep broad reorganization out of a local refactor.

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
