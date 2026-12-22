# Evidence before deletion

Trace how each candidate can be reached. Start with its declaration and contracts, then follow the relevant discovery mechanisms.

- **Local code.** Inspect captures, implicit view data, variable variables, fall-through paths and early returns. An unused return value can still trigger a write, query, event or exception.
- **Framework code.** Check routes, providers, contextual bindings, middleware aliases, commands, schedules, policy and event discovery, component aliases, Livewire lifecycle hooks, configuration and reflection.
- **Persisted references.** Check morph types, stored class names, serialized jobs, cached configuration, published APIs and known consumers outside the module. A pending job can outlive its source release.
- **Dependencies.** Separate unused imports, injected parameters and packages. Check transitive requirements, Composer scripts, plugin and package discovery, development tools, CI and runtime registration. Dependency changes require explicit scope.

Classify each candidate as removable with evidence, simplifiable in place, required or unverified. Preserve uncertain candidates and state what would settle the decision. Record affected callers and the smallest discovery or behavior check after an authorized removal.
