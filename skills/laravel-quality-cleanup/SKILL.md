---
name: laravel-quality-cleanup
description: Clean up Laravel code, redundant comments, stale PHPDoc, orphan files and empty folders, verified dead code, unused dependencies and needless complexity. Preserve behavior and architecture. For layout or naming alone use a readability pass.
license: MIT
---

# Remove unnecessary code and comments

For affected Livewire components or consumers, check `livewire/livewire` in available Composer lock and installed metadata before version-specific advice. Before classifying code as unused, trace component aliases, modular or view-based discovery, package namespaces, hooks, attributes, Blade bindings, events and JS callers. Preserve snapshot names and DOM keys. A missing PHP caller alone proves nothing.

1. Identify the requested kind of cleanup and its file boundaries. For advice, report only. For edits, record baseline behavior and known consumers before removal.
2. For comment work, use the [comment decisions](references/comments.md). Distinguish prose from functional metadata. Protect localized content, including strings inside templates. Report uncertain cases.
3. For structural cleanup, unused code, or a full project pass, follow the [inventory and deletion checks](references/dead-code.md). Inventory the actual source tree before edits and rescan after them. Use the bundled [read-only inventory](scripts/inventory.py) when available. Package removal requires explicit scope.
4. Use the [complexity checks](references/unnecessary-complexity.md) for wrappers, repeated guards and duplicated rules. Preserve short-circuiting, exception order, query counts and effects. Keep changes to queries, architecture and business ownership separate from deletion or comment cleanup.
5. Verify each affected language and consumer as appropriate. Report what was removed, shortened, deliberately retained or blocked. Include before-and-after counts only when measured with consistent scope and units.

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
