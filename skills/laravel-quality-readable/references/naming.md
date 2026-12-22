# Naming without changing contracts

Use the vocabulary of the feature. Name quantities with verified units, such as `$weightGrams`, and booleans as decisions, such as `$requiresApproval`. Distinguish a quoted price from a settled amount. Avoid guessing units from a number.

- Prefer a precise local name when several values compete for attention. A short loop variable in a tiny scope can already be clear.
- Trace implicit consumers before changing a local. Check `compact()`, closure captures, variable variables, view data and template references. A renamed local passed through `compact()` can silently rename a public key.
- Keep framework entry points, named arguments, route parameters, container keys, serialization fields, Livewire properties and events stable. Renaming a contract requires a separate compatibility plan.
- Describe an ambiguous boolean or literal with a local name only if its meaning is known. Changing the function signature, introducing an enum or extracting a configuration setting exceeds a presentation pass.
