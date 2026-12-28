# Architecture decisions

## Start where the application is

Map one operation, such as publishing an article. Locate the public entry points, permission decision, state transition, transaction, downstream effects and tests. Look at a comparable operation that works. Distinguish a real boundary from a folder with a promising name.

| Current shape | First step | When to go further |
|---|---|---|
| Tangled legacy code, few tests | Freeze one visible outcome with a small test or fixture. Name intermediate decisions, remove one verified duplicate and keep signatures. | Extract the first operation with a clear input, outcome and reason to change. Move files only after callers are understood. |
| Conventional MVC monolith | Keep direct reads and simple writes local. Prefer existing controllers, models, policies and Blade components. | Extract shared behavior when a second entry point, complex rule or multi-write transaction appears. |
| Modular monolith | Find the feature's owning module. Follow its providers, routes, namespaces and public entry points. | Expose a focused operation where another module reaches into internals. Avoid cycles and a growing global Helpers or Shared folder. |
| Web plus API, Livewire, Inertia or SPA | Compare validation, actors, response and lifecycle for each UI. Keep transport concerns local. | Share the operation and rules when their meaning matches. Keep presenters and errors appropriate to each interface. |
| Independent services | Identify who owns each write and the existing integration contract. | Use an adapter at an actual network boundary. Preserve timeouts, retries and error mapping. A local transaction cannot roll back a remote effect. |
| Well-factored code | Verify the requested path and stop if the design holds. | Require concrete evidence of drift, cost, defects or change pressure before expanding scope. |

## Before removing a boundary

Trace a real change through the callers and name the cost it imposed. Check what the existing layer quietly enforces, including middleware order, discovery, serialized job names, retry identity and response mapping. Compare leaving it alone with the smallest simplification. Preserve required behavior before removing the old path. A shared business rule can have several legitimate adapters.

Read shared code in both directions. Find callers, then identify feature-specific branches, table names and result mappings inside the shared owner. Which feature change forces an unrelated shared edit? Keep intentional registration and common sequencing. Move a misplaced decision to the feature that owns it only when the change reduces coupling and preserves timing for every caller.

If two modules depend on each other, distinguish a package dependency cycle from a recursive call. Move only the decision that points the wrong way to its existing owner. Verify both consumers and the dependency direction. Avoid a new shared package solely to conceal the cycle.

## Decide who owns each concern

| Observed pressure | Candidate owner | Guard against |
|---|---|---|
| An HTTP controller handles input requiring validation | Form Request for HTTP rules, shared rule objects where inputs overlap | Forcing a request object into a job or action. Keep native validation for non-controller entry points. |
| Controller or component decides business state, emits events and builds the response | A focused operation such as PublishArticle accepting the actor and validated input. Return a model or meaningful result. | A second wrapper that merely forwards the same calls. Keep redirects, flash messages and component state at the edge. |
| Repeated permission decisions | Existing policy for record access or gate for a capability. Apply the same decision wherever needed. | Confusing permission with allowed state transitions, or UI visibility with enforcement. |
| Model contains formatting, HTTP or unrelated workflows | Keep relations, casts, local invariants, scopes and cohesive behavior on the model. Move presentation to a view/component/resource. | An anemic model by decree, hidden writes in getters, or observers that hide essential ordering. |
| Repeated query predicates, projections or many joins | A relationship or scope first, then a named query if multiple consumers need it. | Do not propose a repository for one database and ordinary queries. Complex SQL alone does not justify one. A repository needs a concrete persistence contract that existing tools cannot express cleanly. |
| Invalid combinations of primitive values | Backed enum for bounded values, value object for a rule-bearing value, DTO for a stable boundary with several fields | Changing stored values, JSON scalar types, nullability or old serialized jobs. A DTO alone does not validate input. |
| A large service changes for unrelated reasons | Group by operation and move behavior to the data or policy that owns it. | Replacing one large service with many classes named Manager, Base or Helper without clearer responsibilities. |

## Apply PHP and design principles by asking questions

- **SRP and cohesion.** Which business decision or integration forces this code to change? Extract a pricing rule when the UI and persistence calculate different totals.
- **OCP and Strategy.** Are there multiple real algorithms that vary independently? Prefer a clear conditional or enum until a strategy simplifies variation.
- **LSP and ISP.** Can every implementation honor the same result, failure, retry and side-effect guarantees? Run shared contract tests. Split unrelated capabilities instead of throwing unsupported-operation errors.
- **DIP and IoC.** Inject dependencies at the consumer. Let Laravel resolve concrete dependencies it can build. Bind a narrow contract in the existing provider for a real external boundary or substitution need. Check provider registration and contextual resolution. Keep request, actor and tenant state out of long-lived singletons. Test consecutive jobs or requests when changing lifetimes.
- **DRY.** Share a rule when one decision must change everywhere. Two identical-looking calculations with distinct policies may legitimately diverge. Separate input handling, business rules and display formatting.
- **KISS and YAGNI.** Ask what would get harder if a layer disappeared. Keep classes that protect a contract or a real decision. Avoid introducing events for writes that must succeed together. Prefer composition to deep base controllers.
- **Readability.** Name the business condition, flatten nested branches with equivalent early returns, replace ambiguous booleans with meaningful types when warranted, and explain reasons in comments. Keep types compatible with callers, framework hooks and inheritance. Confirm dynamic references before removing apparently dead code.

## When to leave the approach alone

Follow project naming and the framework's defaults for new code where they fit. Prefer an existing Laravel helper or generator when its output matches the project. Avoid renaming existing tables, routes or classes to satisfy a style list. A facade can remain when the dependency is clear and the boundary is testable.

For repeated predicates, reuse a relationship or scope when the rules truly match. Keep an appropriate query builder or parameterized SQL projection for reporting. Before changing query style, compare tenant filters, soft deletes, row cardinality, casts, events and database plans.

A small controller can accept a Form Request and persist validated data through Eloquent. An existing action can remain an action. Keep a useful existing service or repository. Do not add or remove a layer for uniformity. Suggest a new layer only after identifying a remaining concrete cost, comparing a simpler local fix and stating the trade-off.

Keep route declarations unless there is a demonstrated routing problem. Grouping routes by controller is a style choice. When a routing change is explicitly requested, compare verbs, names, middleware order, parameters and URL generation. Do not convert Eloquent properties to PHP attributes as a side effect of moving logic.

## Moving files without losing behavior

Draw a before/after map for one operation. Follow PSR-4 mappings, casing on Linux, routes and names, provider boot order, dependency bindings, policy/event discovery, Blade aliases, Livewire component names, translations, config, factories, migrations and tests. Search for string-based references, front-end route helpers and package registration. Stored morph types, scheduled tasks and queued class names may outlive the release.

Use compatible aliases or staged migrations where references persist. Keep already-applied migration history intact. Prove discovery, rendering, job compatibility and rollback before dropping old names. A folder reorganization can be a public change. Do not introduce a Modules tree to fix a single long method.
