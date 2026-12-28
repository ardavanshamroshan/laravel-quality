# Does this boundary earn its cost?

Use this for consequential design choices. Keep a narrow review proportional to the decision.

## Separate requirements from preferences

Identify the observable requirement, actual callers and deployment units. Distinguish committed compatibility promises from a possible future integration. Treat a preferred pattern, a sibling project's conventions and an earlier recommendation as proposals unless explicitly required. If a design is mandated, show its costs and the smallest compliant option.

## Trace one real operation

Follow a representative change through every owner. At each disputed hop, identify the input, output, decision, caller and failure behavior. A short chain of small classes can still force unrelated edits. Show one such change, duplicated rule, extra failure mode or contract that can drift. File counts, route prefixes and class length alone establish none of these.

- **Dependencies.** Follow actual calls, imports, container bindings and events between modules. Distinguish a dependency cycle from recursive execution. Identify who owns the write and which direction a dependency must point. Check a second consumer before moving shared code.
- **Interfaces.** Compare browser sessions, jobs and external clients. Identify what each adapter translates. Version the contract that varies. Check serialized jobs, existing clients and discovery before proposing namespace changes.
- **Transport.** Distinguish an in-process router call from a network request. Trace serialization, actor propagation, middleware, error mapping and retry identity. Only infer worker contention when deployment and request scheduling support it.
- **Failure.** Trace one rejection, interrupted write or retry. Identify where validation, authorization, scope, revision checks, audit, atomicity and delivery guarantees live. If a shortcut skips one, explain how to retain it before recommending removal.

## Trace ownership in reverse

Take a shared component on the path and read its other branches. Search for callers and registrations, then look for dependencies encoded as strings, configuration keys or payload fields. Check a second feature. A generic name can hide knowledge of each consumer's storage or lifecycle.

Use one change to locate the cost. If renaming a feature table requires editing a shared transaction wrapper, identify who knows the table and who guarantees the transaction. Let the feature supply the smallest policy input where justified. Preserve lock order, scope and timing. A provider registering handlers, or a common runner applying the same rule to every handler, may already be the right owner.

Show the caller → shared component → feature-specific decision, the edit it forces and the simplest safe alternative. If there is no measurable cost or ownership conflict, keep the design.

## Decide

Compare keeping the design with the least disruptive alternative against the same criteria. Include replacement only when a real constraint warrants it. Weigh change effort, compatibility, failure recovery and ongoing maintenance. State the strongest reason to keep the current design and what evidence would reverse your choice. If information is missing, keep the decision conditional.

For each disputed boundary, give a concise verdict (keep, simplify, consolidate, remove or investigate), the concrete tradeoff, and one parity check. Preserve a healthy design without inventing work.

**Example.** A web form and a partner controller may share one operation when they implement the same transition. A direct call is unsafe if the router alone rejects stale writes. Retain the current path until both callers enforce the same rule and an old revision leaves state unchanged. A remote consumer may still need a versioned adapter even when the form no longer builds JSON.
