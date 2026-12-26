# Before executing project code

Decide whether each selected case has a safe execution target. A testing label, a path name or a database name is insufficient. Determine the behavior of setup, teardown, traits and bootstrap from the relevant non-sensitive source.

## Evidence required

- Use an existing isolated harness with a documented, non-sensitive summary of the effective resources, or self-contained tests that construct all resources in memory without booting the application. The summary must cover the selected run and all its workers. A stale CI result or an assumed default is insufficient.
- Never inspect private configuration files, process variables, generated caches or raw connection strings. Never request their values. If an override could change the target, require a trusted isolation check that reports only the result and resource type. If none exists, skip that run and identify the missing assurance.
- Keep writes within the disposable fixture. Account for all connections used by migrations, factories, tenant switching and teardown. Each worker needs its own resources. An in-memory test cannot establish server-specific locking semantics.
- Require dedicated ephemeral state for queues, locks, caches, sessions and file storage. Reject tasks that could affect a shared service. A key prefix alone is insufficient. Keep the developer's services and settings unchanged.
- Verify that outbound delivery is blocked before application bootstrap. Use fakes for mail, payments, webhooks and other remote effects. Check subprocess boundaries separately. A fake cannot prove live delivery.
- Use only the requested test selection and existing tooling. Keep generated assets in an isolated workspace. Skip checks requiring deployment or live integrations.

## Example decision

An order test uses an in-memory connection, but a listener also dispatches to a queue with an unknown target. Plan the queue assertion and report that the listener prevents a verified isolated run. A pure calculation test may proceed only if its own bootstrap is independent and execution was requested.
