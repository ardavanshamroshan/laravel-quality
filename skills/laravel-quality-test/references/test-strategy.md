# Choose evidence by behavior

Use the narrowest layer that exercises the real decision. Add another layer when the first cannot observe the relevant effect.

| Boundary | Useful evidence |
|---|---|
| Calculation or transition | Unit cases for exact units, thresholds, rounding stage, time zones and invalid states. Compare expected values derived independently of the code under test. |
| HTTP, API or a defined access rule | Feature test with the intended middleware. Separate valid but denied requests from authorized invalid input. Assert response shape, visible fields, persistence and side effects. |
| Livewire, Blade and localization | Exercise hydration, rerender, submit and error display. Check stable keys, escaped text, translated messages, mixed digits and RTL layout. Use browser evidence for focus and interactions. |
| Livewire form timing | Use the [Livewire checks](livewire-4.md) for version-specific binding, request, hydration and browser assertions. |
| Search and equality | Vary stored fixtures independently of input. Include historical forms that bypass current write normalization. Where digit scripts are interchangeable, cross English, Persian and Arabic digits and include mixed input. Assert ordered IDs, totals and exclusions for near matches, leading zeros and literal wildcards as the contract requires. Compare SQL and in-memory consumers and check collation on the target engine when relevant. Exercise exact identifiers separately. |
| Query growth | Compare one and many rows under the same conditions, including rendering and serialization. Record repeated reads and verify identical results. Avoid hard-coding a global query total. |
| Data and migrations | Use representative populated and empty fixtures on the target engine. Check constraints, backfill, compatibility with old readers and realistic recovery. |
| Concurrent writes | Coordinate two independent connections on the intended engine. Assert winners, final state and effects separately. Repeating one request sequentially only tests retries. |
| Jobs and integrations | Test outer commit and rollback, dispatch, handler, repeated delivery, timeout and unknown outcomes. A queue fake alone does not run the handler. |
| Interface migration | Compare both callers with equivalent data and clocks. Verify the old and new response contracts and resulting state. Record each transport separately. |
| Architecture and cached configuration | Run relevant discovery, namespace, binding or route checks. Exercise cached and uncached paths in isolation if deployment depends on both. |
| Templates, assets and deployment scripts | Check compilation, rendered output, generated styles, relevant build and local script tests. Compare deterministic artifacts only when the toolchain and inputs match. |
