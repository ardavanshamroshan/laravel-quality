# Proof and review

## Review discipline

Start from what the user asked to judge. For a diff, describe regressions introduced by the change. Trace related code outside the diff to verify a claim. Keep pre-existing problems separate unless they directly block the change. For a snapshot, never attribute an issue to a commit or individual without evidence.

Prioritize by observable impact and likelihood. Use the team's labels when available.

- **High.** Normal operations fail, data is misattributed, a durable change can be lost or duplicated, or access rules are not preserved. Spell out the trigger.
- **Medium.** A credible edge case, bounded regression, inconsistent output or measured performance problem changes behavior.
- **Low.** Localized maintainability cost with a concrete example of how edits can drift.
- **Optional.** A stylistic preference or newer idiom with no demonstrated defect. Omit from narrow bug reviews.

State evidence separately from impact. A reproduced failure has a command or fixture and an actual outcome. A source-confirmed issue has a complete trace. A hypothesis lists the unknown and the check to settle it. Do not promote a hypothesis to a certainty or count the same underlying fault repeatedly.

**Example finding**

> Medium · Source-confirmed in the diff · ReportsController::index. The new export link drops the selected month even though the export handler defaults to the current month. A user looking at May in July receives July's report. Pass the validated month when generating the URL. Freeze the clock in July, open May, follow the generated link and assert the exported rows belong to May.

With no actionable findings, say so and name material gaps. For a broad audit, summarize strengths, exact coverage, priority fixes, structural work and optional modernization. Give scores only when requested, state weights, mark missing evidence and keep the scoring subject explicit.

## Check a completion report

Match each claim to the exact revision, command, suite, data engine and execution mode. Keep overlapping groups separate. Compare assertion changes with the original acceptance criterion, particularly after deleting comments, editing fixtures or refreshing snapshots. Distinguish counts of files touched in a batch from the complete diff against the initial working tree. Report missing evidence without implying a failed run.

## Test proportional to the change

1. Read the existing test runner, environment overrides, cached configuration, migrations, base test case, external services and CI commands. Avoid copying secrets. Framework test helpers can reset databases. Use a verified disposable target, sandboxed storage and fakes for real delivery, payments and third parties. If unavailable, report the limitation and perform the safe checks.
2. Reproduce a defect with a failing example when feasible. For a refactor, characterize the observable behavior before moving code. Do not memorialize a known bug as the intended contract. Preserve any intentional behavior change as a separate assertion.
3. Choose evidence by boundary.

| Change | Useful evidence |
|---|---|
| Pure rules or value objects | Unit cases for boundaries, precision, invalid inputs and state transitions |
| Eloquent or schema | Database test with distinct keys, reload, inverse relations, defaults and affected constraints |
| HTTP, component or API | Actor and scope, success, validation and denial. Assert shape, side effects, redirect destination or visible page. |
| Browser behavior | Component checks, relevant bundle/type checks, one real interaction path when feasible |
| Concurrent writes | Two real connections on the intended engine, retry and final state. A sequential in-memory test cannot establish locking behavior. |
| Queue or integration | Dispatch timing, handler outcome, duplicated delivery and upstream failure. A fake provider does not prove live delivery. |
| Namespace, provider or framework change | Discovery, bindings, serialized references, autoloading, affected entry points and broad regression suite |

4. Use project-pinned tools when present. Examples after isolation checks include `php artisan test --filter=BookingTest`, `vendor/bin/pest tests/Feature/BookingTest.php` or `vendor/bin/phpunit --filter BookingTest`. Choose the installed runner. Use existing Pint in check mode and configured PHPStan/Larastan or project equivalents. Do not add tools to satisfy a checklist or run automatic rewrites for a read-only task.
5. Widen to related tests, downstream consumers and the full suite when impact warrants or requested. Compare failures and skips by name with baseline. Recheck after the last change. Report exact scope, engine, pass/fail/skip counts when known and any checks not run. Never claim zero regressions from a partial run.
