# Evidence before deletion

## Inventory the filesystem

From the project root, run `python3 <skill-directory>/scripts/inventory.py app routes resources config database tests` with the actual in-scope directories. Include other first-party roots such as modules, public assets, bootstrap and language files where applicable. Inspect root manifests separately. If Python is unavailable, traverse the same roots bottom-up with native filesystem tools. Never rely on Git or a files-only search to find empty directories.

- Compare paths with tracked, modified, deleted, untracked and ignored entries. Distinguish stale committed paths from local remnants. The helper lists files, empty leaves, all recursively empty directories (including leaves), skipped entries and unreadable paths. It makes no reachability decisions. Inspect exclusions for legitimate project sources. Mark inaccessible or skipped coverage explicitly.
- Count hidden files and placeholders as content. Keep symlinks, mounts, runtime and generated paths, dependency trees, configured discovery roots and required writable directories intact. Verify path references, including build scripts and deployment conventions. During authorized cleanup use an empty-directory-only operation deepest first, below approved roots. Stop on new contents. Never feed an inventory directly into recursive deletion.
- For a full pass cover declarations and consumers by category. Check PHP classes, interfaces, enums, traits, controllers, requests, resources, actions, services, queries and DTOs against PSR-4 paths and old namespaces. Trace Blade components and Livewire aliases, view namespaces and dynamic names. Check configuration keys, Vite entries, JS imports and globs, CSS URLs, fonts, public paths and stored media references. Separate test-only and externally callable symbols. A missing literal match only identifies a candidate.
- Report each group as removable with evidence, required, misplaced or unverified. For authorized edits repeat the same inventory, check obsolete references and verify affected consumers. Give counts for the same roots, explicit exclusions and outstanding uncertainty. A passing test suite alone does not establish a clean tree.

## Verify consumers

Trace how each candidate can be reached. Start with its declaration and contracts, then follow the relevant discovery mechanisms.

- **Local code.** Inspect captures, implicit view data, variable variables, fall-through paths and early returns. An unused return value can still trigger a write, query, event or exception.
- **Framework code.** Check routes, providers, contextual bindings, middleware aliases, commands, schedules, policy and event discovery, component aliases, Livewire lifecycle hooks, configuration and reflection.
- **Persisted references.** Check morph types, stored class names, serialized jobs, cached configuration, published APIs and known consumers outside the module. A pending job can outlive its source release.
- **Dependencies.** Separate unused imports, injected parameters and packages. Check transitive requirements, Composer scripts, plugin and package discovery, development tools, CI and runtime registration. Dependency changes require explicit scope.

Preserve uncertain candidates and state what would settle the decision. Record affected callers and the smallest discovery or behavior check after an authorized removal.
