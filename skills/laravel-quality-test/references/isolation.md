# Before executing project code

Read the runner, bootstrap, base test case, setup and teardown, test traits, CI configuration and relevant scripts first. Check effective targets without displaying secrets. See the installed version's testing documentation, for example [Laravel testing environments](https://laravel.com/docs/13.x/testing#environment).

- **Configuration.** Reconcile process overrides, `phpunit.xml`, `.env.testing` and any cached configuration. A testing label alone cannot establish isolation. Avoid clearing a shared cache or changing a developer's environment.
- **Data.** Confirm every connection used by migrations, seeders, factories, tenant switching and cleanup is disposable. Database refreshes and parallel workers can reset or create databases. Use separate targets per worker. In-memory SQLite cannot establish server-specific SQL or lock semantics.
- **State.** Isolate Redis, sessions, locks, queues, filesystem roots, storage and browser fixtures from real data. Prefixes do not make a whole-store flush safe. Use disposable infrastructure for destructive operations. Keep active workers away from test messages.
- **Delivery.** Fake payment, SMS, mail, webhooks and other remote effects before their first use. For Laravel HTTP clients use selective fakes and prevent stray requests where supported. Other SDKs and subprocesses need their own isolation. Never infer external delivery from a fake.
- **Tooling.** Build in an isolated directory if assets or caches could overwrite existing work. Check that browser targets and deployment script tests use local fixtures. Do not deploy, install dependencies or start live integrations as part of routine verification.

If isolation is uncertain, describe which dependency blocks the run and the smallest safe alternative. A pure unit test is independent only if its bootstrap is independent too.
