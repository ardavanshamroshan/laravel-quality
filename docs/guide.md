# Engineering guide

[← Laravel Quality](../README.md) · [Prompts](#prompts) · [References](#supporting-material)

## Choose the scope

| Request | Skill | Boundary |
|---|---|---|
| Remove a stale explanation | `cleanup` | Check that no tool or test consumes it first. |
| Break up a dense pricing expression | `readable` | Preserve the exact arithmetic, timing and units. |
| Share a discount rule between two callers | `refactor` | Prove both callers have the same policy before sharing. |
| Change when a discount applies | Explicit feature or bug fix | Specify the new business outcome before editing. |
| Prove the discount boundary | `test` | Choose planning, isolated execution or writing tests. |

The review skill always stops at a proposed check. For other skills in a source-only trial, add **Report only. No edits, app boot or test execution.** The skills can propose verification steps without running them.

## Required quality checks

These are team standards for the relevant code. They apply without asking for a separate performance, testing or architecture review. A read-only review flags issues. An edit task corrects confirmed problems within its scope. If a necessary change falls outside that scope, the skill identifies the remaining issue and gives the smallest follow-up.

| Required outcome | Evidence or action |
|---|---|
| Controller input has a Form Request when validation is needed | Preserve normalization, nested fields, authorization order, redirects, error bags and JSON responses. Input-free routes need no request class. Livewire and jobs retain their native boundaries. |
| Thin controllers and cohesive classes | Look for independent reasons to change, repeated business decisions, transaction orchestration and presentation logic mixed together. No arbitrary line-count threshold. |
| No N+1 or hidden rendering queries | Trace explicit queries and lazy relationships in accessors, serializers, components and templates. Compare one and many records. |
| No confirmed dead code or unused dependencies left in scope | Check dynamic references, container resolution, package discovery, tests, worker jobs and configuration. Keep uncertain references pending evidence. |
| Security requirements survive every change | Check server-side permission, tenant and field scope, data visibility and applicable protections. Verify a denial with valid input. Preserve legitimate behavior and required audit records. |
| External and background work has defined failure behavior | Bound time and batch size. Verify retries, transaction timing, effects and recovery without contacting live providers. |
| Readable code and useful comments | Keep domain terms, implicit contracts, localized content, tooling directives and non-obvious reasons. Leave short, clear code alone. |
| Reviewable large changes | Record existing work, group by intent, verify each batch and distinguish baseline issues from new ones. |
| Preserved behavior and data | Prove success and failure outcomes, permissions, persistence, concurrency and side effects where relevant. Distinguish a test that was run from a recommended test. |

## Decisions that require evidence

| Current situation | Appropriate response |
|---|---|
| Single database, simple Eloquent reads and writes | Keep Eloquent. Omit repository suggestions. |
| A controller validates one field inline, saves and redirects | Introduce the Form Request if refactoring that boundary. Keep the save direct. Leave the named route and model declaration alone. |
| Multiple steps share a business rule | Reuse an existing service, action, handler or domain method. A focused service can help when nothing suitable exists. |
| A useful repository or service is already in place | Keep it. Judge the real responsibility and cost before adding or removing anything. |
| Routes are declared separately | Keep the route style. Grouping by controller is optional. |
| Model properties are supported by the installed version | Keep them. PHP attributes are an option when they solve a specific problem or the user requests them. |
| A project has unconventional folders | Follow existing boundaries. Only recommend a move after showing a real ownership or discovery problem. |
| The code already meets the checks | Say so. No artificial work or mandatory list of suggestions. |

A common write flow is **Form Request → controller → existing service or action → persistence**. Laravel resolves the Form Request before entering the controller method. A simple controller can call Eloquent directly. An existing module can keep its handlers. The team requires the validation boundary and cohesive behavior. It does not require a particular number of classes.

## Comment policy

The shared default is concise English prose where the project has no language policy. To make English mandatory for your team, include this instruction in your project's conventions.

> Write code comments in English only. Preserve translated messages, localized UI, data, license text and tool directives. Keep a short reason when the rule would otherwise be easy to break.

A comment such as `// Save the order` above `$order->save()` adds little. A verified constraint such as `// Settle at the accepted quote, even after a price update.` can prevent a costly mistake. Check build and test consumers before deletion.

## Reporting results

For one small fix, describe the change, proof and remaining uncertainty in a few lines. For large changes, separate each group of edits and its verification. Record existing staged, unstaged and untracked work before editing.

| Report section | What to include |
|---|---|
| Scope | Files or workflows inspected, changed, preserved and excluded. State how any counts were measured. |
| Decisions | Reason for the change, contract preserved, deferred work and risks. |
| Verification | Baseline and final results, command or selection, environment, exclusions and actual evidence for each capability. |
| Delivery | What remains local, staged, committed, pushed or deployed, when relevant. |

For example, if a suite passes 95 tests including 12 invoice cases and excludes HTTPS, report **95 passed, including 12 invoice cases. HTTPS was excluded.** Zero skipped tests in the selected suite says nothing about excluded groups.

## Further reading and design decisions

| Article | Adopted in this kit | Where judgment matters |
|---|---|---|
| Benjamin Crozat, *20 Laravel best practices for 2026* | Prefer existing framework facilities, test real workflows, isolate HTTP, retain production bug regressions and use the right database engine in CI. | Match support dates to official sources. Introduce local Eloquent strictness incrementally where it helps. Preserve healthy modular layouts. |
| Maab Saleem, ButterCMS, *19 Laravel best practices for developers in 2026* | Preserve API contracts, bound external calls, process large datasets safely and plan schema recovery. | Neither a controller line limit nor a fixed timeout captures the problem. Keep useful reporting queries. Choose cache freshness and invalidation before caching. |
| Sahil Darji, LaraCopilot, *25 Rules for Clean, Maintainable Apps* | Keep shared migrations intact. Verify commit timing, explicit field selection, typed transformations and project CI checks. | Use supported syntax and the existing toolchain. A new model attribute, framework package or formatter is optional. |
| John Kristan F. Torremocha, *Laravel Best Practices That Separate Beginners from Professionals* | Separate HTTP validation from business decisions, measure repeated queries, handle slow integrations and verify deployment configuration. | A feature can require an immediate payment result. Decide which work may be deferred before introducing queues. |

**Example — order confirmation.** The caller needs an accepted order and a confirmed total. Keep that result synchronous. If an existing worker sends mail, check whether the queue connection already waits for commit. Prove rollback sends nothing, a committed order triggers the expected confirmation and a retry respects the delivery rule. This change alone gives no reason to add a repository, cache or new queue infrastructure.

**Example — order listing.** A page for 20 orders performs 21 reads because it loads each customer separately. Load the needed relationship at the query boundary. If the page also queries totals inside an accessor, fetch the totals with an aggregate in the list query. Compare one and twenty records, including order, pagination, fields and totals. A fixed number of relationship queries can be correct.

Laravel 13 documents [job dispatch during transactions](https://laravel.com/docs/13.x/queues#jobs-and-database-transactions) and [preventing stray HTTP requests](https://laravel.com/docs/13.x/http-client#preventing-stray-requests). Verify the installed version and actual transport before using either.

## Prompts

```text
$laravel-quality-review Review the current diff for regressions and violations
of our quality rules. No edits. Separate optional suggestions.

$laravel-quality-cleanup Clean only the catalog module. Verify dead code
and injected dependencies before removal. Preserve public behavior.

$laravel-quality-readable Make the selected controller easier to scan.
Keep the same view keys, query order and return behavior. No new layers.

$laravel-quality-test Assess checkout coverage. Propose cases for expired
quotes and retries. Report only, without booting the application.

$laravel-quality-refactor Refactor checkout using the current architecture.
Fix inline controller validation, mixed responsibilities and repeated queries.
Characterize current behavior first and run focused tests afterward.

$laravel-quality-modern Check the installed PHP and Laravel versions.
Show genuine upgrade blockers and deprecations. No dependency changes.

$laravel-quality-audit Audit the current app. Sample reads, writes and
background work. Show what you verified and the three most useful fixes.

$laravel-quality-migrate Plan parity between the existing Livewire editor and
a new API. Retain existing behavior. Do not implement the migration yet.

$laravel-quality-security Implement our invoice rule. Only the assigned
editor in the active workspace can edit a draft. Keep the existing guard
and response format. Test allowed and denied cases with isolated fixtures.

$laravel-quality-teach Explain one decision in this change, give me a
practice exercise and tell me how to prove I understand it.
```

## Supporting material

- [Comment cleanup](../skills/laravel-quality-cleanup/references/comments.md), [deletion checks](../skills/laravel-quality-cleanup/references/dead-code.md) and [unnecessary complexity](../skills/laravel-quality-cleanup/references/unnecessary-complexity.md)
- [Readability](../skills/laravel-quality-readable/references/readability.md), [naming](../skills/laravel-quality-readable/references/naming.md) and [examples](../skills/laravel-quality-readable/references/examples.md)
- [Test strategy](../skills/laravel-quality-test/references/test-strategy.md), [isolation](../skills/laravel-quality-test/references/isolation.md), [regression checks](../skills/laravel-quality-test/references/regression.md) and [verification reports](../skills/laravel-quality-test/references/verification.md)
- [Workflow checks](../skills/laravel-quality-review/references/workflows.md) and [review evidence](../skills/laravel-quality-review/references/proof.md)
- [Design and responsibility decisions](../skills/laravel-quality-refactor/references/design.md)
- [Version guidance](../skills/laravel-quality-modern/references/versions.md) and the optional [read-only metadata helper](../skills/laravel-quality-modern/scripts/profile.py)
- [Interface parity and rollback](../skills/laravel-quality-migrate/references/parity.md)
- [Security controls and verification examples](../skills/laravel-quality-security/references/controls.md)
- [Coaching](../skills/laravel-quality-teach/references/coaching.md)

The version helper is optional. Run `python3 .agents/skills/laravel-quality-modern/scripts/profile.py .` from a Laravel root after project installation. It reads selected Composer metadata without starting Laravel. Use CI and deployment information to determine the actual target runtime.

## Limitations

- These are instructions for a coding agent. Results depend on access to the code, supported tooling, test isolation and the scope of the request.
- Verification of a specific control covers only the behavior examined. A local test cannot establish deployment or live delivery.
- The optional version helper needs Python 3.8 or newer. It reads local Composer metadata and never starts Laravel.
