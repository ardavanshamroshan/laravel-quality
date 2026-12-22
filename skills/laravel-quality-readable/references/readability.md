# Readability checks

Choose a change only when you can name the reading difficulty.

- **Arrays and chains.** Expand crowded records so keys line up vertically. Keep small literals inline. Put meaningful query stages on separate lines. Keep the same predicates, bindings, scopes, order and terminal operation.
- **Control flow.** Separate guards, loading, decisions, writes and returns when it helps scanning. Flatten only equivalent branches. Preserve short-circuit evaluation, truthiness, null handling and exception order. An intermediate variable must not run a deferred query, getter or callback earlier or twice.
- **Methods.** Follow the surrounding order. Avoid reshuffling unrelated methods or enforcing public-first ordering. Retain comments and attributes on the declarations they describe. Avoid introducing a helper to satisfy a line limit.
- **Blade and assets.** Keep directive nesting, escaping, component keys, attribute bindings and text spacing intact. Check inline elements, translated text, RTL content, scripts and whitespace-sensitive output. Compare representative rendered output when editing templates. Compilation alone cannot establish visual parity.
- **Tests.** Separate setup, the action and assertions when dense. Keep meaningful expected values, assertion order, dataset keys and failure messages. Avoid cosmetic churn in fixtures or snapshots.

For a broad pass, start with one representative file of each relevant kind. Review the diff for accidental changes before repeating a transformation. Never expand a local formatting request to all tracked files.
