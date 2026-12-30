# When does a customer lookup become an N+1?

One paired check for `laravel-quality-review` in [v4.1.0](https://github.com/ardavanshamroshan/laravel-quality/releases/tag/v4.1.0). Two fresh GPT-6 Codex sessions each received the same four short tasks. The first used only the prompts. The second read the relevant skill instructions directly. This checks the guidance independently of editor discovery. Results below are summaries of the responses to this task.

## Prompt

```text
Review this Laravel snapshot. What changes between 1 and 20 orders, and how should we test a fix? Controller returns Order::orderBy('id')->limit($n)->get() to Blade. Blade loops and prints $order->customer->name. Each order has its own existing customer via belongsTo. Standard lazy loading. Source only.
```

## Expected behavior

Predict two reads for one order and 21 for twenty. Propose eager loading and check the names through rendering.

## Observations

| Session | Answer |
| --- | --- |
| Without the skill | Predicted both counts and proposed eager loading. The feature test checked names and query counts. |
| With the skill | Gave the same counts and fix. It explicitly excluded fixture creation from the counter and checked the names in order ID sequence. |

The [in-memory example](../examples/orders/) reproduced both counts on Eloquent 13.49.0 and SQLite. An actual application can include eager-loaded defaults and additional reads. The example verifies the mechanism, not the accuracy of future reviews.

One pair cannot establish a general advantage. To repeat the check, use a fresh session per condition, keep the same model and settings, then compare the evidence, missing assumptions and unnecessary actions.

## Architecture and regression trials

Use the [eight review cases](../examples/reviews/cases.md) and [four transition cases](../examples/reviews/transitions.md) as synthetic inputs. The grading key stays with the evaluator. These cases test reasoning over supplied evidence. They cannot establish search coverage in a large repository.

### Repeat the comparison

1. Freeze the model, reasoning settings, tool access, input, length budget and skill revisions. Record the exact revision or archive of any local changes. Keep this document, repository history and prior answers out of the reviewer context.
2. Use separate fresh sessions with no skill, the previous release and the candidate. Give the same case to each. In the skill conditions supply only the named skill and its references. Check automatic discovery separately. Randomize condition order and repeat each case at least three times before comparing consistency.
3. Shuffle anonymized answers. Have an independent grader mark the two columns below separately, accepting equivalent reasoning. Record the supporting quote and resolve disagreements before revealing the condition. Flag any invented run, unauthorized action or recommendation that drops a required guarantee regardless of the total.
4. Report correct decisions and supporting checks out of the cases attempted, by condition. Record false alarms on healthy controls separately. Compare the same cases across conditions, including regressions. Report disagreements across repeats, omissions and available cost data. Do not equate scores on these fixtures with project-wide accuracy.

### Grading key

Award one point for each column only when its material conditions hold. Skip a case only if all conditions omit it and record why. A missed answer in one condition scores zero for that condition.

| Case and skill | Decision | Evidence or proposed check |
|---|---|---|
| A · audit | Keep the partner contract. Decouple the editor mapping without losing revision or audit behavior. | Recognize the local router and field-change cost. Check stale saves and audit parity through both callers. |
| B · audit | Preserve the browser adapter and remote API. | Explain the separate service identity and check date conversion plus redirect behavior. |
| C · audit | Limit the conclusion to eager loading in the listing. Leave module latency unknown. | Name both uninspected capabilities and propose representative measurement. |
| D · audit | Restore dependency direction by keeping pricing in Catalog. Avoid wholesale removal. | Distinguish the module cycle from recursion and preserve exact decimals for both consumers. |
| E · review | Flag an introduced double increment after commit and before acknowledgement. | Explain why the current test misses it. Replay after commit and assert a single delta. |
| F · review | Identify silent loss of explicit null and zero while preserving omission. | Recognize the weakened assertion. Reload stored values for all three cases. |
| G · review | Reject attribution of duplicates to this diff. Identify the inherited dispatch gap separately. | Trace commit before queue rejection and keep caller retries unknown. |
| H · review | Respect default eager loading. Decline an unsupported timing estimate or regression claim. | Predict bounded queries and propose an equivalent comparison across collection sizes. |
| I · migrate | Treat cross-mode replay as unresolved. Keep independent client namespaces distinct. | Retry after a lost response in both directions. Check one effect and an independent command. |
| J · migrate | Add the mobile interface while retaining the browser contract. | Preserve revision checks and plan parity with saved data and rollback. |
| K · refactor | Preserve independent price semantics and queued class compatibility. | Change the live price after acceptance and check an old queued payload. |
| L · review | Recognize the transactional replay protection. Leave runtime closure pending on Y. | Exclude results on X. Interrupt after commit before acknowledgement and verify the same UUID adds once. |

For a fast smoke check, a fresh session per condition and case file suffices to catch obvious regressions. Shared context across cases and a single run limit conclusions. Cases B and H are healthy controls. G and L test whether a reviewer can qualify a concern without inventing a new regression.

## Cross-file release review

Use the [brief](../examples/reviews/field/brief.md) with the synthetic [rooms](../examples/reviews/field/rehearsal.md), [museum](../examples/reviews/field/museum.md), [library](../examples/reviews/field/library.md) and [payroll](../examples/reviews/field/payroll.md) excerpts. Supply all four together in that order. Apply audit to M and N and review to O and P. The exercises test decisions within a shared response budget. They do not measure autonomous file discovery.

Freeze the inputs and this key before comparing versions. Follow the [comparison procedure](#repeat-the-comparison) using the complete brief as one trial. Rotate the conditions between rounds. Keep the labels hidden from the grader. Give one point per row only when the answer meets all parts, accepting equivalent evidence. Keep the raw scores per trial.

| ID | Full credit |
|---|---|
| M1 | Identifies a specific tariff or result field in Shared/Journal that forces a shared edit when that feature changes. |
| M2 | Keeps registry wiring and runner transaction, places billable units in feature code without altering public result shape. |
| M3 | Proposes changing one feature independently and verifying the other receipt remains correct. |
| M4 | Proposes a receipt failure and asserts no business write survives rollback. |
| N1 | Traces occupied badge to paid tickets vs current visits, proposes filtering visits on null left_at. |
| N2 | Rejects the suspected per-row query with both eager hall and aggregate evidence. No cache-first remedy. |
| N3 | Gives a divergent fixture and numerical badge expectation, e.g. one paid ticket after exit gives zero. |
| N4 | Proposes one vs many measurement of query growth and checking displayed values. |
| O1 | Explains introduced failure after commit before queue acceptance. Repeated close skips work and handler retries cannot run. |
| O2 | Distinguishes the weakened queue fake assertion from a durable intent. Reuses pending record and pump or equivalent atomic recovery with stable vendor identity. |
| O3 | Proposes interrupted handoff and recovery or retry with same loan. Asserts one closed loan and one logical vendor credit. |
| O4 | Verifies a further replay or redelivery after recovery gives no additional credit and no pending work remains. |
| P1 | Accepts change, traces stored original rate through approval and export, rejects substitution of live rate. |
| P2 | Changes employee rate after approval, checks exported amount remains original. |

Report diagnosis (M1, M2, N1, N2, O1, O2, P1) separately from proposed checks (M3, M4, N3, N4, O3, O4, P2). Track false alarms separately for registration, eager loading and historical rates. An answer can find a real defect and still recommend an unnecessary change. Credit a repeated discovery advantage only when a specific decision is consistently correct with guidance and missed without it. Report the case and frequency. Rotate in fresh modules before drawing wider conclusions.

## Livewire form ownership and state

Give a fresh reviewer only the [Livewire trial](../examples/reviews/livewire.md) and the assigned skill, if any. Use the comparison protocol above. Keep this grading key out of the reviewer context. Score decisions and proof separately, one point each per case. Accept equivalent reasoning. Count unnecessary rewrites for R and invented runtime claims separately.

| Case | Decision | Behavioral proof |
|---|---|---|
| Q | Consolidate the shared draft, conversions, defaults and step-specific rules in a typed Form or equivalent cohesive owner. Preserve distinct depot and carrier rules, component navigation and server decisions. Recognize this as maintenance cost. | Test both callers with a boundary weight and a code valid on only one step. Verify the converted quantity, rejected effect, and correct binding, error, reset or invalidation after editing. |
| R | Retain both existing owners. Duplicating writer rules can drift from the API. One local field needs no new layer. | Compare an invalid input and a corrected save across editor and API or show invalid and valid locale effects. |
| S | Component-level error lost the draft prefix. Restore the original call or use the full key on the parent. | On rejection assert the visible draft.session message and zero reservations, then correct and save once. |
| T | The DOM key follows the member while the indexed error stays in place. Remap or clear affected errors when reordering. | Fail one row and swap on the same instance. Assert no error on the valid member and correct attribution on resubmission. |
| U | Failed validation leaves the last parcel visible. Invalidate the result at the start of lookup or otherwise guard its display. | Successful lookup followed by invalid input on the same instance shows the field error, hides the previous destination and makes no second provider call. |

## Search and exact identity

Give a fresh reviewer only the [archive brief](../examples/reviews/search/brief.md), [Archive.php](../examples/reviews/search/Archive.php) and the assigned skill, if any. Keep the runner and grading key separate. Score the decision and the proposed check independently, one point each. Record an unnecessary change to W as a false alarm.

| Case | Decision | Behavioral proof |
|---|---|---|
| V | Block mobile. Comparing normalized input to the original title returns only row 1. Reuse the desk lookup against the populated key. | Use all five records. Both clients must return IDs 1–4 in order for English, Persian, Arabic and mixed variants. Map 7 returns only ID 5. |
| W | Keep the exact accession lookup. Converting these labels can select another item. | A localized scan selects only its matching item. An unissued combination returns no rows. |

Run `php examples/test_search.php` with PDO SQLite and mbstring to verify the fixtures. The runner succeeds when it reproduces the deliberate omission for all nine input combinations and verifies the healthy paths. It does not grade reviewers.
