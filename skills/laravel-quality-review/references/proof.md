# Proof and review

## Review discipline

Start from what the user asked to judge. For a diff, describe regressions introduced by the change. Trace related code outside the diff to verify a claim. Keep pre-existing problems separate unless they directly block the change. For a snapshot, never attribute an issue to a commit or individual without evidence.

Prioritize by observable impact and likelihood. Use the team's labels when available.

- **High.** Normal operations fail, data is misattributed, a durable change can be lost or duplicated, or access rules are not preserved. Spell out the trigger.
- **Medium.** A credible edge case, bounded regression, inconsistent output or measured performance problem changes behavior.
- **Low.** Localized maintainability cost with a concrete example of how edits can drift.
- **Optional.** A stylistic preference or newer idiom with no demonstrated defect. Omit from narrow bug reviews.

State evidence separately from impact. A reproduced failure has a command or fixture and an actual outcome. A source-confirmed issue has a complete trace. A hypothesis lists the unknown and the check to settle it. Do not promote a hypothesis to a certainty or count the same underlying fault repeatedly.

For each durable step, ask what survives a stop immediately afterward. Distinguish rejection before enqueue, a handler retry and an acknowledgement lost after acceptance. A pre-write crash test misses all three. A unique destination row can still receive the same increment twice.

**Example recovery check.** Start with no dispatches for a shipment. Reject enqueue after the shipment commits. Retry the original request, restore the queue and allow recovery. Replay once more. Expect one shipment with its original ID, one logical dispatch accepted by the fake carrier and no pending work. A queued job alone proves no delivery. If the provider cannot deduplicate an uncertain outcome, specify reconciliation before another attempt.

For structural debt, name a change that should stay in the feature. Check another consumer still gets the same result and that generic guarantees remain in force.

**Example finding**

> Medium · Source-confirmed in the diff · ReportsController::index. The new export link drops the selected month even though the export handler defaults to the current month. A user looking at May in July receives July's report. Pass the validated month when generating the URL. Freeze the clock in July, open May, follow the generated link and assert the exported rows belong to May.

With no actionable findings, say so and name material gaps. For a broad audit, summarize strengths, exact coverage, priority fixes, structural work and optional modernization. Give scores only when requested, state weights, mark missing evidence and keep the scoring subject explicit.

## Check a completion report

Match each claim to the exact revision, command, suite, data engine and execution mode. Keep overlapping groups separate. Compare assertion changes with the original acceptance criterion, particularly after deleting comments, editing fixtures or refreshing snapshots. Distinguish counts of files touched in a batch from the complete diff against the initial working tree. Report missing evidence without implying a failed run.

## Describe a regression case

Give the smallest fixture, action, observable assertion and counterexample. Use synthetic values. A test plan is the end of the review. All runtime checks belong to a separate testing task.

| Change | Evidence to propose |
| --- | --- |
| Pure decision | Inputs immediately below, at and above the threshold |
| Relation or schema | Distinct parent and child keys, expected order and field values |
| HTTP or component | Expected response, visible state, validation and denial for the relevant actors |
| Concurrent writes | Two independent operations on the target engine and the final invariant |
| Queue | Expected number, order and timing of effects, including duplicate delivery |
| Provider or namespace | Discovery, bindings, serialized references and affected consumers |
