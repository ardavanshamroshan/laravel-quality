---
name: laravel-quality-review
description: Review a Laravel diff, pull request or specific workflow for concrete regressions, correctness and required team standards. Read-only.
license: MIT
---

# Review a Laravel change

Read-only. Review the specified diff, path or workflow. For a PR use the actual base and merge base. For local work include relevant staged, unstaged and untracked files. With no Git history, describe a snapshot. Do not expand a diff review into an app audit.

1. Identify what changed for a caller. Follow the affected behavior through the real schema, consumers and asynchronous effects where applicable.
2. Use [workflow checks](references/workflows.md) for the touched boundaries and [proof](references/proof.md) for severity and verification. Confirm a real trigger before reporting a defect. Treat the Form Request rule as a team standard. Missing it alone is not a runtime failure.
3. Lead with material findings, ordered by impact. Give file and line or symbol, trigger, consequence, evidence, smallest remedy and a regression check. Separate inherited debt and unverified risks from introduced issues. Include only relevant inherited issues.
4. With no actionable issues, say so and name material gaps. Do not invent suggestions to fill a quota.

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
