---
name: laravel-quality-cleanup
description: Simplify local Laravel PHP code, remove confirmed dead code and unused dependencies, and reduce nesting without changing architecture or behavior.
license: MIT
---

# Clean Laravel code locally

Confine work to the requested files or operation. For an explicit cleanup, simplify local implementation without changing contracts or introducing architecture. For advice, stay read-only.

1. Establish a behavior baseline. Inspect imports, unused variables, constructor parameters, private helpers, unreachable branches, stale comments, deeply nested conditions and repeated local expressions. Prove redundancy. Preserve short-circuiting, exception order, query count and side effects.
2. Verify indirect use before deleting. Check routes, container bindings, providers, event discovery, Blade aliases, Livewire hooks, reflection, serializers, scheduled tasks, stored class names, queued jobs and public consumers as applicable. Unused local imports are distinct from removable Composer packages. Leave uncertain cases in place with evidence needed. Dependency removal requires an explicit dependency-change scope.
3. Use direct language, equivalent guard clauses and small local simplifications. Correct in-scope recurring queries with existing eager loads or precomputed data. For issues requiring new files, cross-layer moves or changed validation timing beyond the request, record the specific follow-up. Preserve approved file boundaries.
4. Review the minimal diff. Use project formatting checks on touched files and relevant tests. Report what was removed, what was kept and why. Never turn a cleanup into a service extraction, directory migration or version upgrade.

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
