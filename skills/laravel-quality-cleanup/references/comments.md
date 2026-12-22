# Comment cleanup

Classify each relevant comment by its purpose before changing it. Judge usefulness without guessing authorship.

| Decision | When to use it |
|---|---|
| Remove | It narrates an obvious statement, duplicates a signature, repeats the task history, marks a trivial section or contains abandoned code with no active purpose. |
| Shorten or translate | The reason is useful but verbose or outside the team's comment language. Place the shortest accurate explanation immediately above the relevant decision. |
| Keep | It records a verified non-obvious constraint, ordering dependency, rounding rule, compatibility reason or operational limit. Keep active issue references and actionable TODOs. |
| Protect or investigate | A compiler, analyzer, generator, build, test or legal requirement may depend on the text. Preserve it until its consumer and replacement are understood. |

For example, remove `// Get the current user` before `$request->user()`. Keep `// Settle at the accepted quote even if the live price changes.` when that rule is verified. Verify actual execution order before retaining a claim that middleware must run first.

## Language and scope

Apply the explicit project language rule. For English-only comments, remove redundant prose and translate useful reasons into concise English. Keep localized UI, messages, fixtures, strings and data intact. Preserve required notices and machine-readable metadata. If a protected block conflicts with the language policy, report the exception.

Inventory tracked and relevant untracked source files within scope. Exclude vendor and generated output unless requested. Use syntax-aware identification for each language, including mixed Blade, PHP, HTML, JS and CSS. Check shell shebangs and directives. A raw text or script-range search only identifies candidates. Never replace all matching text. Document unparsed files, exclusions and whether counts mean blocks, lines or files before claiming zero remaining comments.

## Hidden dependencies

- Preserve meaningful PHPDoc such as generics, array shapes, templates and magic properties. Check runtime annotations, IDE metadata, formatter controls, static analysis suppressions, bundler hints, legal notices and source maps.
- Check whether Tailwind or another tool discovers classes in a comment. Compare the generated selectors or representative rendered styles. If a class must be retained, use the project's supported explicit source mechanism in a separately scoped change.
- A test may inspect a Blade comment. Identify the visible or structural contract before proposing a replacement assertion. Do not silently change the test or the build configuration during comment-only work.
- Preserve token boundaries, line breaks affecting JavaScript, whitespace around inline HTML and Blade output. Compare relevant parsing, compiled templates, rendered output and builds when safe. A passing formatter cannot establish equivalence.
