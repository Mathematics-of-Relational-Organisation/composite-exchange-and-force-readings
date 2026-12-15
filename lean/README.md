# Lean sources for Volume VIII

This package contains 1 local module. The [package manifest](../DEPENDENCIES.json) identifies each prerequisite by version and checksum. Build the full route with `make lean` at the manuscript root. The [proof guide](../proofs/README.md) explains the scope of the formal evidence.

The [module inventory](../proofs/modules.tsv) lists source locations across the route. A shared module lives in the earliest package required by all its users. Package location alone does not specify which book states a theorem. Use the [selected statements](../proofs/Statements.md) to match a declaration to its mathematical use.

| Local source | Selected declarations here |
|---|---:|
| [MroExchange.Probes](MroExchange/Probes.lean) | 13 |
