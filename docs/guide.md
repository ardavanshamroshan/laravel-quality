# Engineering guide

[← Laravel Quality](../README.md) · [Prompts](#prompts) · [References](#supporting-material)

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
