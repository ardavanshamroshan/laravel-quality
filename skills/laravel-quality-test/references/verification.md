# Report the evidence

Start with the verdict for the requested behavior. Keep small reports brief. For multiple areas, use one row per acceptance criterion.

| Area | Baseline | Final evidence | Remaining uncertainty |
|---|---|---|---|
| Example listing | Repeated customer reads | Same rows, bounded query growth in isolated SQLite | Production timing unmeasured |
| Example notification | No baseline available | Dispatch asserted with a fake | Handler and remote delivery unverified |

- Name the runner, test selection, runtime, data engine and isolation outcome. Omit private paths, raw command arguments and configuration values. Distinguish local execution, CI results, source inspection and user-supplied historical results.
- State passed, failed, errored, skipped and excluded cases separately when known. A group left out of a command is excluded even when the runner reports zero skips. Identify zero matches, incomplete runs and retries.
- Keep tests and assertions separate. Never add overlapping suites. Explain changes in counts, test edits, resource limits or fakes that reduce confidence.
- State what remains blocked and how to settle it. Do not infer deployment, external delivery, functional parity or a performance gain from an unrelated green run.
