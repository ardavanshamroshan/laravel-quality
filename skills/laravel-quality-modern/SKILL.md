---
name: laravel-quality-modern
description: Assess or apply compatible PHP and Laravel modernization, verified deprecations and framework upgrade requirements. Use for version-specific decisions, not routine feature work.
license: MIT
---

# Modernize Laravel and PHP by version

Determine whether the user wants advice, compatible source edits or a dependency upgrade. Default to analysis when the target or permission to edit is unclear. An instruction to modernize source alone does not authorize package changes.

1. Use [version guidance](references/versions.md). Compare Composer constraints, lock, installed code, deployed runtime targets and CI. Optionally run `python3 <this-skill-directory>/scripts/profile.py <app-root>` for selected metadata without booting the application.
2. Identify concrete incompatibilities and evidenced deprecations first. For each one, identify the supported replacement, source, affected behavior and test. Mark any unconfirmed claim. Keep version support distinct from team style.
3. Keep supported getters, casts, model properties, route declarations and container bindings when they work. Never recommend a syntax conversion solely because it exists. If new syntax solves a real local problem, explain the benefit and verify equivalence in the exact supported versions.
4. For requested edits, isolate compatibility changes from optional rewrites. Check public signatures, hydration, serialization, mass assignment, dependency resolution and worker compatibility as applicable. Report remaining blockers and what was tested. If there is no necessary change, say so.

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
