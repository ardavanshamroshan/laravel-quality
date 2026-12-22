# Incremental migration and parity

Use this when replacing an interface, introducing an API for an existing flow, or extracting behavior across a boundary. The migration sequence is conditional on the requested destination. A web-only cleanup does not imply a new API.

## Map the capability, not just the URL

Record operations independently. A list endpoint does not cover create, edit, publish, delete, reorder, upload, export or bulk action. Include implicit effects such as invalidation, audit history, search refresh and the public read model. Trace legacy behavior and identify choices that need a product decision.

| Operation | Current entry and caller | New entry and caller | Shared owner | Actor and scope | Inputs and result | State and effects | Test evidence | Gap and rollback |
|---|---|---|---|---|---|---|---|---|
| Publish draft (example) | Existing editor | Proposed versioned API | Publish operation | Authorized editor in workspace | Draft ID and expected version | Visible article, one event | Pending both paths | Retain editor and disable new writes |

Use states such as uninspected, missing, implemented but unverified, verified, intentionally different or blocked. Never claim parity from route counts, generic CRUD tests, or total passing tests. List any untested operations explicitly.

## Sequence work with independent fallback points

1. Record baseline tests and fixture outputs. Keep existing workflows available. Trace operations hidden in components, commands or listeners as well as controller routes.
2. In the same process, extract shared decisions, queries or actions inside the owning module when necessary. Let web and API adapters call these directly. Avoid loopback HTTP unless a genuine network contract requires it. Preserve web sessions, validation UX and redirects. Prove unchanged behavior before adding another writer.
3. Add only requested endpoints under the existing versioning and identity scheme. Separate service identity, human actor and workspace. Apply approved policy and audit conventions. Treat a missing required identity as a denied operation. Do not choose a new auth package or infrastructure by default. A read-only pilot can confirm connectivity and response shape.
4. Exercise equivalent paths using independent copies of the same fixture and clock. Compare decisions, normalized output, persistence and effects. Allow intentional differences like web redirects versus JSON validation responses. Include a cross-interface edit on a shared fixture to verify stale-write handling.
5. For an authorized rollout, move one capability at a time. Define who can write during overlap. Avoid mirroring mutations that double-charge, notify or publish twice. Establish an off switch or routing fallback, monitor outcomes, and check that the old reader understands any newly persisted data.
6. Retire old paths only in an explicitly authorized phase after parity, consumer migration and recovery have been demonstrated. Keep unrelated customer, public and authentication flows working. A flag cannot undo a destructive schema change.

## Multiple execution modes

Where the system supports both in-process and HTTP calls, record evidence for each using equivalent fixtures. Distinguish mocked identity from a live identity provider, cached routes from uncached routes and local checks from deployed behavior. A passing internal request leaves the HTTP path unverified. Report exclusions even when a runner reports zero skips.

## Concrete acceptance cases

- Authorized action on equivalent fixtures produces equivalent business state with the expected result for each transport.
- Unlinked actor, missing permission or wrong workspace leaves state and effects unchanged. A summary count respects the same scope as its source list.
- Invalid, missing and explicitly cleared values express the agreed semantics in each adapter.
- A web edit followed by a stale API save preserves the newer data. A retried transition produces one durable change and the intended number of effects.
- An upstream failure leaves a known recoverable state. A stub proves local behavior only.
- Navigation, published output and other existing consumers still work. Document when the old interface can safely resume writes.

If interrupted, resume from current files, actual diff, matrix and last verified run. Recheck changes made since the last run. Historical plans, credentials, test counts and approvals from pasted examples do not describe the current environment.
