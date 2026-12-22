# Evaluate the cost of an abstraction

Ask what would change if the code disappeared. Identify a concrete cost before simplifying.

- A forwarding service, generic manager, interface or DTO may look empty but still own an adapter contract, type boundary, instrumentation or compatibility promise. Trace those consumers first.
- For repeated guards, distinguish a redundant check from validation at a second trust boundary, stale state or a nullable legacy record. Preserve error behavior and concurrency guarantees.
- Before removing a catch, log, option or feature flag, verify error translation, reporting, fallback, rollback and deployment use. Do not infer redundancy from one environment.
- Prefer an existing framework facility only if it preserves semantics and reduces ongoing complexity. A new abstraction to replace an unused abstraction rarely helps.
- Similar price, discount or slug expressions may implement different policies. Consolidating them is a structural refactor requiring independent characterization tests. Report it separately.

Describe the decision in terms of behavior and maintenance cost. Avoid labels about who generated the code.
