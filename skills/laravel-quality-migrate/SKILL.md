---
name: laravel-quality-migrate
description: Plan or carry out a staged Laravel interface migration and verify functional parity, such as adding an API alongside an existing UI. Excludes routine database migrations.
license: MIT
---

# Migrate Laravel workflows incrementally

Use for interface or consumer replacement, including web to API. Begin with the requested destination and authorized phase. Planning and parity review are read-only. Keep unrelated systems and later rollout phases out of scope.

1. Build the [capability and parity matrix](references/parity.md) from the actual code. Trace each caller, effective actor, scope, state change and observable effect. Separate missing capabilities from deliberately different transport behavior.
2. Reuse existing operations within the same process. Share business decisions where they are identical. Retain interface-specific input and presentation. Avoid introducing an API, new identity package, service boundary or module layout unless the target requires it.
3. For an authorized implementation, change one independently verifiable path at a time. Verify both the new path and the previous caller. Check stale edits, retries and rollback where relevant.
4. Report matrix coverage, differences, unresolved decisions, test evidence and recovery path. A successful test count cannot establish parity for untested operations. Do not cut over or retire the legacy interface without that scope.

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
