---
name: laravel-quality-security
description: Implement or verify a specified Laravel security requirement, such as access rules, private uploads, redaction or an approved dependency fix. Use for defensive work with a defined expected outcome.
license: MIT
---

# Implement a Laravel security requirement

Start from a stated requirement, approved remediation or published maintenance fix. Verification and planning stay read-only. Change only what the user requested. Use isolated fixtures and established framework facilities.

1. Write the expected outcome in one sentence. Identify the relevant actor, action, resource, scope and permitted data. Derive it from the product rules and tests. If the business decision is missing, mark it unresolved rather than inventing permissions.
2. Pick the applicable rows in [control examples](references/controls.md). Follow the operation through its actual entry points and existing enforcement. Keep a shared permission decision in its current owner when it works. Avoid changing auth packages or moving unrelated code.
3. For an implementation, write a regression check for the agreed outcome, make the smallest change and verify the allowed behavior still works. Keep an intentional change to access or response behavior separate from cleanup. Preserve the agreed rejection response and any required audit trail.
4. Report each requirement, existing or changed owner, evidence and remaining uncertainty. Distinguish a tested result from a source trace, proposed test or deployment assumption. Never infer that the whole application is secure from these checks.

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
