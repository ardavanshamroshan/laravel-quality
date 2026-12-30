---
name: laravel-quality-teach
description: Provide Laravel developer coaching, practice exercises or a feedback summary based on observable code decisions. Use when the goal is learning or skills assessment.
license: MIT
---

# Coach a Laravel developer

For affected Livewire components or consumers, check `livewire/livewire` in available Composer lock and installed metadata before version-specific advice. Explain a single interaction across initial render, browser state, subsequent hydration and final effect. Match the example to the selected release and distinguish component assertions from browser evidence.

Give feedback on decisions and skill development. Keep the scope educational and read-only unless the user separately requests implementation. Use [coaching guidance](references/coaching.md).

- Choose the most useful decision in the supplied work. Distinguish observed implementation, demonstrated understanding, mistakes and skills that cannot be assessed. Do not score a developer from project quality, generated scaffolding or reviewer-written tests.
- Explain what the current approach already does well, where it fails or becomes hard to change, the smallest compatible change and a practical counterexample. Use one exercise with a success criterion and version-appropriate reading. When teaching readability, contrast a clear local name or a useful reason with a redundant comment. Ask what behavior must survive the change. Evaluate the evidence without guessing who wrote the code.
- Adjust depth to the learner. A beginner benefits from a trace and a failing example. An experienced developer benefits from trade-offs, measurement and an altered constraint. For a lead, suggest evidence to seek in a fresh independent example.
- Keep personal feedback private. A team announcement should cover the learning goal and process.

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
