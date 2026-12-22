# PHP and Laravel version decisions

## Determine the supported baseline

Read the correct app's `composer.json` including PHP constraints, framework constraints, platform overrides and development dependencies. Compare `composer.lock` with Composer installed metadata, actual CLI PHP and the CI, FPM, container or worker environment that will run the change. A constraint is a range. A lock selects a build. A platform override affects dependency resolution. None alone proves the deployed runtime.

The optional `scripts/profile.py` uses Python 3.8+ and the standard library. Pass the directory containing composer.json. It prints only selected package/version and file-presence clues. Null means metadata unavailable, an empty map means no tracked entries in that source. Its mismatch list covers packages present in both sources. Production installs may omit dev tools. Custom vendor layouts or Composer environment overrides may require manual inspection. Never infer active architecture, PHP runtime or deployment from the output.

## Verify a specific recommendation

For maintenance work, record the date and distinguish active bug fixes, security-only coverage and end of support using the official policy. Use published package notices and the project's existing maintenance reports to plan scoped updates. Treat missing evidence as unknown. A newer release or a blog's version label alone establishes no upgrade deadline.

1. Identify the exact symbol, behavior, PHP floor and affected package, including Livewire or another package if it owns the feature. Inspect the installed code and tests where available.
2. Follow the environment's documentation instructions. When Context7 is required or available, resolve the official name first, then use the returned versioned ID for one focused concept per lookup. Keep within the local command limit and sandbox rules. Keep queries free of private code and credentials. On quota errors report the limitation and suggest `npx ctx7@latest login` or `CONTEXT7_API_KEY`. Do not present memory as retrieved documentation.
3. Check the matching official upgrade guide, release notes, PHP migration guide and tagged framework source. A major-version docs page can show additions missing from an early patch. Where documentation is incomplete, state the precise evidence gap. If an API is unconfirmed, leave the compatible form in place.
4. For each material item report current form, verified status and source, supported target, semantic difference and smallest proof. Label as **broken now**, **required for the target**, **formally deprecated**, **optional improvement**, **local convention** or **unverified**. Reserve deprecation claims for an explicit versioned notice or runtime evidence.

## Common traps

| Proposal | Decision and proof |
|---|---|
| Replace `getFooAttribute()` or `setFooAttribute()` | A typed `Attribute` getter or setter may improve clarity on supporting versions. Traditional syntax alone is no defect. Check both directions, nulls, original values, appended fields and serialization. Do not leave two implementations. A query in a getter remains a query after a syntax change. |
| Replace `$casts` with `casts(): array` | Verify the installed method and inheritance, then preserve enum values, nullable behavior, dates, time zones, decimals, encryption and existing hashing. Avoid double transformation. |
| Adopt `#[Fillable]` | Laravel 13 documents `Illuminate\Database\Eloquent\Attributes\Fillable`, singular. Verify the exact installed build. Laravel 13 can merge property and attribute lists. Compare effective fillable and guarded behavior before and after. An unguarded model differs from an empty allowlist. Never widen accepted input to quiet a failing write. Verify claim-specific authorization separately. |
| Introduce scopes, metadata, middleware, validation or controller attributes | Check namespace, target, repeatability, constructor, discovery, registration and order on this patch. Check the actual resolved routes and behavior. Avoid double registration. |
| Add native PHP syntax | Verify minimum supported PHP on every runtime. Check named arguments, public parameter names, overriding methods, framework injection, hydration, reflection, old serialized data and null handling. Do not blindly apply strict types, final classes or readonly properties. |
| Upgrade framework or packages | Separate from feature work. Check support status on the review date and compatibility of runtime, extensions, plugins, test runner, static analysis, workers and frontend adapters. Read intermediate upgrade guides. Review lockfile changes and defaults for sessions, cache, queues and middleware. Keep a rollback path. |

Use official references matching the detected version. Examples include [Laravel 12 container](https://laravel.com/docs/12.x/container), [Laravel 12 attribute transformations](https://laravel.com/docs/12.x/eloquent-mutators), [Laravel 13 mass assignment](https://laravel.com/docs/13.x/eloquent#mass-assignment), [Laravel 13 upgrade](https://laravel.com/docs/13.x/upgrade), [Laravel support policy](https://laravel.com/docs/13.x/releases#support-policy) and [PHP migration guides](https://www.php.net/manual/en/appendices.php). Examples illustrate decisions, not a fixed release target.
