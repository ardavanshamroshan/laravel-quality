# Livewire decisions

Apply only sections reached by this task. Follow the active skill’s scope and execution limits. During review, audit or planning, use local source and supplied evidence only. Describe regression cases as proposals. Links identify sources and never authorize fetching.

## Version and runtime

- Locate the owning app, including modules, package providers, configured namespaces and view-based components. Follow the route or caller through Blade, PHP and JavaScript. Include a shared operation when a Livewire consumer depends on it. Skip unrelated paths even if Composer includes Livewire.
- Compare `livewire/livewire` in the relevant Composer lock (including transitive packages) with available installed metadata. The lock selects a build. Installed metadata describes a local installation. Neither establishes the deployed JS. State the relevant version and evidence when a conclusion depends on it. Compare each side of an upgrade separately.
- A constraint, folder name, Laravel major, branch or conflicting inventories cannot confirm the running release. In that case keep version-independent checks and identify what would settle the rest. Apply 4.x features below only to a confirmed 4.x build or an explicit 4.x target. Check minor and patch support in actual declarations and assets. For other releases preserve their own supported behavior.
- Verify one Alpine initialization. With manual ESM bundling register plugins before `Livewire.start()`, check layout script configuration and rebuild assets on upgrades. Account for published assets, hashed update URLs, custom middleware and configured layouts. Check the actual server driver. The [stream guide](https://livewire.laravel.com/docs/4.x/wire-stream) excludes `wire:stream` under Laravel Octane. An installed Octane package alone does not establish that runtime.

## Choose the owner

- Keep static presentation in Blade, local interaction in Alpine, server-driven state in the component and shared business rules with their existing owner. Simple authorized CRUD can stay direct. Keep established class, single-file or multi-file organization. Preserve working class routes. Check `Route::livewire()` for view-based full pages, named routes, bindings, middleware, `#[Layout]` and `#[Title]`. For packages verify provider registration, view namespaces and distributable filenames.
- A child component has an independent snapshot and lifecycle. Use it for independent server behavior. For partial rendering with shared state consider a v4 `@island`. Check which other regions must refresh. Use a Blade partial when neither lifecycle nor independent rendering is needed.
- Parent updates normally skip existing children. Use small `#[Reactive]` inputs for parent-owned values. Use one `#[Modelable]` property for a child input and avoid conflicting root bindings. Prefer direct calls for simple relationships. Scope `#[On]`, named event arguments and `wire:ref` targets to the intended instance. Follow actual listeners through the final effect.

## Trace the second request

- Follow initial `mount()` through render, dehydration, browser snapshot, reconstruction, updates, action and next render. `mount()` runs once per component instance. Rebuild transient dependencies on subsequent requests where needed, e.g. in `boot()`. Keep rendering free of writes and measure repeated reads. Check whole-array replacement separately from indexed changes in update hooks. In v4 a replacement can trigger one consolidated update.
- Minimize public serialized data. Reapply necessary query constraints when reloading models or collections. Use supported value types first. For custom Wireables or synthesizers verify round trips, nulls and nested replacements. Use `ArrayShapedSynth` only with compatible array-only hydration.
- Treat writable fields, action parameters and event payloads as input. Keep internal helpers non-public. Check the actor, resource scope and current permission at the consequential operation, including after permissions change. Confirm required middleware persists on updates. `#[Locked]` protects client immutability, leaves values visible and allows server changes. Model identity protection still requires authorization. Keep private data out of snapshots.

## Forms, feedback and persistence

### Decide who owns the inputs

- Assess the whole component when reviewing form architecture or changing input ownership. Trace each affected submit path across traits, Blade wrappers, Alpine, validation, writes and visible errors. Compare fields, normalization, rules, messages and resets across steps, including manual checks and delegated validators. A series of small actions can hide a single scattered form.
- For related inputs spread across actions, repeated create/edit logic or validation mixed with workflow decisions, explicitly weigh a typed `Livewire\Form`. Name the fields and a concrete change it would simplify, or explain why keeping the current owner is simpler. Keep simple inputs inline. Reuse an existing editor or domain validator when it owns the rules. A class name, line count or inline `validate()` alone proves no defect. Reserve Form Requests for HTTP controllers.
- Group cohesive input state and validation. Keep screen transitions and events in the component and trusted decisions with their owner. A shared field may have different rules by step. Validate only the active step, then the complete required payload at the final write. Preserve rule timing and avoid validating hidden fields from other paths.
- Trace a proposed move through `wire:model`, JS access, update hooks, reset calls, tests and every error consumer. Inside `$form`, `addError('title', ...)` is prefixed automatically. On the component and in Blade use `form.title`. Check an invalid submission, correction and successful effect, plus a step switch where a value valid in one path fails in another.

### Check the interaction

- For ordinary text inputs on **4.1 through 4.x** without extra listeners, distinguish local changes from network requests.

| Binding | Client sync | Server update |
|---|---|---|
| `wire:model` | Input | Next action |
| `wire:model.blur` or `.change` | Named event | Next action |
| `wire:model.live.blur` or `.live.change` | Input | Named event for changed value |
| `wire:model.live` | Input | During editing, normally debounced |

- When upgrading from v3 or 4.0, use `.live` before the event modifier only when server feedback is required then. Preserve intentional deferral and compatible `.lazy` behavior. Verify explicit listeners, dependent select keys, debounce duration (the forms and binding guides differ) and child bubbling (`.deep`) against shipped JS. See [upgrading](https://livewire.laravel.com/docs/4.x/upgrading) and [wire:model](https://livewire.laravel.com/docs/4.x/wire-model).
- `#[Validate]` normally runs on server property updates. `onUpdate: false` disables automatic validation. Use `rules()` for runtime rules and an empty `#[Validate]` to opt a field into update validation. Verify full validation including untouched fields before persistence, or trace delegated validation and error mapping. Preserve localized errors, allowed nested fields and omission versus null, false or zero. Check [forms](https://livewire.laravel.com/docs/4.x/forms) and [validation](https://livewire.laravel.com/docs/4.x/validation).
- Use a semantic `wire:submit` form. It prevents normal submission and disables submit controls during a request. Avoid a second save via `wire:click`. Preserve drafts on failure. After a successful result, submit invalid input and check whether the previous result is still presented as current. On reopen, row removal or reordering, verify errors still belong to the right draft and row. Stable DOM keys alone do not remap indexed error paths. `reset()` restores declared defaults, which can differ from mounted values or leave typed fields uninitialized. `wire:dirty` tracks client/server divergence. A sync can clear it before a database write.
- For uploads verify `WithFileUploads`, size/type validation, preview eligibility, private storage, controlled names, authorization and temporary or failed-write cleanup. Avoid the reserved name `upload`. Livewire downloads buffer Base64 data, including streamed downloads. Consider authorized HTTP delivery for large files.

## Rendering, cost and concurrency

- Use `#[Computed]` on components for derived reads. Default memoization lasts one request. Invalidate an already evaluated value after a relevant write, e.g. `unset($this->products)`. Avoid computed properties on form objects. Check actual key scope, user, tenant, permission changes and invalidation before persisting or sharing caches. Compare query growth and exact results together.
- With `WithPagination`, reset the right named paginator after filtering and order deterministically. Validate `#[Url]` values and test nullable defaults, history and bookmarks. Use `#[Session]` for small preferences with appropriate keys. Account for tabs sharing a session.
- For expensive regions compare viewport `#[Lazy]` with post-load `#[Defer]`, island loading and `wire:init`. Keep placeholder and component root types aligned. Use `placeholder()` on classes, `@placeholder` in supported views. Check default isolation, request count and bundling before adding `#[Isolate]`. Bound `wire:poll` frequency, visibility and stopping conditions. Consider `wire:intersect.once` for one-time work.
- Keep dependent actions ordered. For `#[Async]`, parallel live updates, polling or autosave, trace overlapping snapshots, reversed completion and retries. Prefer independent effects. `#[Renderless]` suits operations requiring no markup update. `#[Json]` runs asynchronously without rendering. Handle rejected validation promises in JS, independently of Blade errors. It remains a Livewire action, separate from a REST contract.
- With `wire:sort` verify stable `wire:sort:item` identifiers, zero-based position, allowed destination and consistent stored order after reload. Only the destination handler runs for a cross-group move. Check competing reorders where relevant.

## DOM and JavaScript

- Keep one root, closed tags, stable unique `wire:key` values across reordered records and consistent wrappers around changing conditionals. Changing identity can discard drafts. Limit `wire:ignore` to externally managed DOM and synchronize it explicitly. Use `wire:replace` only for intentional reset. Test focus and cursor retention.
- Prefer direct `$wire` access over duplicating Alpine state. Use `wire:bind`, `wire:text`, `wire:show` or `#[Js]` for appropriate local effects. Hidden DOM remains present. Check CSP-compatible expressions and script initialization, including `@script` for class component scripts. Scope interceptors to action, component message or HTTP request. Use a supported post-morph hook such as `onMorphed` for updated DOM.
- Prefer targeted `data-loading` or `wire:loading` with `wire:target`. Verify `wire:cloak`, `wire:offline` feedback and recovery after uncertain saves. Keep `wire:confirm` separate from server enforcement. Check keyboard access, responsive layout, localization and focus with the existing UI library. Flux is optional. For `@teleport` use a single root outside the component and restore focus. Check scoped styles, reduced motion and supported `wire:transition` or `#[Transition]` behavior on the selected patch.
- For `wire:navigate` and redirects verify history, `wire:current`, scroll, flash and safe prefetch. Use `livewire:navigated` where each visit needs setup. Clean up global listeners and interceptors. Place matching `@persist` keys outside components and check stale state after account changes.

## Deployment and proof

- Revisit a tab opened before deployment when a property is renamed, initialized in `mount()`, retyped or changes meaning. Check compatibility before recommending a [release token](https://livewire.laravel.com/docs/4.x/release-tokens). Where supported, prefer component-level expiry for local incompatibilities. Verify refresh behavior and draft handling. Ordinary markup changes alone rarely warrant expiry.
- For framework contributions isolate a minimal failing case with the framework’s runner. For each material finding identify the trigger, code path and observable consequence. Use the existing runner for component cases including later requests, invalid and denied operations, persisted values, events, redirects and effect counts. For a retry, specify interruption, replay identity and final count. Follow the active skill's permission and isolation limits.
- Browser evidence covers event timing, morphing, navigation, focus and races. Component `set()` bypasses browser binding. For required blur feedback, type an invalid title, tab away and expect a request and visible error before submit. Verify invalid submit leaves storage unchanged, then correct and save once. If feedback is required only on submit, deferral is correct.
