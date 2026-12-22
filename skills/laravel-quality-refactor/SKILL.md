---
name: laravel-quality-refactor
description: Restructure an existing Laravel workflow while preserving behavior. Use for thin controllers, Form Requests, shared decisions, repeated queries and misplaced responsibilities.
license: MIT
---

# Refactor a Laravel workflow

Change structure while preserving required behavior. A request for a plan remains read-only. Use [design decisions](references/design.md) for responsibility, dependency and namespace choices. Consult the relevant [workflow checks](references/workflows.md) when touching queries, integrations, jobs, caching or schema.

1. Trace one workflow and characterize its public outputs, database state and effects. Identify the actual reason to change. If behavior is already broken, isolate the defect and expected result before restructuring. Keep out-of-scope fixes separate.
2. For controller validation, reuse or extract a Form Request. Laravel resolves it before the method body. Compare prerequisite checks, permission timing, normalization, nested fields, validation bags, web redirects and JSON errors. Test invalid, denied and successful requests. Preserve custom precedence or explain a conflict before changing behavior.
3. Keep simple calls direct. For multi-step work with duplicated decisions, a controller receiving a Form Request and calling a focused service is often a good fit. Prefer an existing action, handler, domain method or other coherent owner. Pass the actor and validated values. Avoid forwarding-only layers and never couple a reusable operation to an HTTP request.
4. Resolve repeated queries where data is loaded. Keep accessors and rendering free of SQL. Compare one and many rows. Check that changes to selected columns and eager loads preserve keys, ordering, pagination and serialized fields.
5. Re-run behavior tests, review the final diff and explain which responsibility moved, why it moved there and which contracts stayed stable. Keep broad reorganization out of a local refactor.

## Laravel quality rules

Understand the current approach. Preserve required behavior. Fix the actual problem in its existing owner with the simplest solution that fits. Verify the outcome. Leave working code alone when no change is justified.

### Required checks in the requested scope

1. Read project instructions, nearby code, callers and tests. Match advice to supported PHP and Laravel versions. Trace the actor, input, decision, data, side effects and response. Preserve unrelated work.
2. Use a Laravel Form Request for web/API controller input requiring validation. Pass validated values onward. Preserve authorization order, error responses and messages. No empty request class for input-free endpoints. Livewire, CLI and jobs keep their native boundaries.
3. Flag fat controllers and God classes by mixed responsibilities, independent reasons to change and duplicated business decisions. Size alone proves nothing. Keep HTTP coordination thin and core rules in one appropriate place.
4. Prevent N+1 queries, including lazy loads and explicit SQL inside accessors, serializers, Blade and rendering loops. Trace indirect reads and verify query growth on representative collections.
5. Check dead code, unused imports, injected dependencies and packages. Confirm dynamic callers, discovery and configuration before removal. Never uninstall a package just because a text search is empty.
6. Preserve security requirements on every affected path. Verify the actor, permission and resource scope separately from validation. Allow only intended writable and visible fields. Preserve parameter binding, output escaping, CSRF and session protections where applicable. Keep secrets and private data out of logs, fixtures and reports. Treat conflicts between observed behavior and required protection as separate decisions.
7. Preserve contracts, data integrity, concurrency and recovery. Bound external calls and large reads. Confirm what happens on timeout, retry and rollback before changing delivery timing. Keep shared migration history intact.
8. Verify test isolation before booting the app. Use disposable data and fake external effects. Check success, failure and applicable denial outcomes, including stored state and side effects. Retain regression tests for confirmed fixes where feasible. Report missing proof.

### Decision order

Apply every relevant check. In reviews and plans, report only. In edit tasks, fix confirmed issues within the authorized scope first. Separate behavior changes from cleanup. Flag anything blocked or outside scope.

Suggest optional improvements last and only for a concrete remaining problem. Prefer an existing owner or built-in facility before adding a dependency. Never require services, repositories, interfaces, folder moves, grouping routes by controller or PHP attributes. For simple single-database CRUD, keep direct Eloquent and omit repository advice. Recommend no new layer when the existing design works.
