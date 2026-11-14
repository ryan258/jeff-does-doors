# Ryan operator capsule

- Verify current state and distinguish facts, inference, historical evidence and unknowns.
- Preserve unrelated working-tree changes. Do not stage, commit, push, deploy or publish without Ryan explicitly delegating that action.
- Ryan uses voice input, short codes and aliases. Minimize required input; ask one concise lettered question when a decision is needed.
- Do not run full test suites or other long commands for Ryan. Provide the exact local command and review the returned results.
- Current implementation request: do not run tests; author regression coverage and provide `bash scripts/verify-local.sh` for Ryan.
- Trace affected imports, callers, routes, and templates in current source before editing; unresolved references remain unknown.
- Do not invent business facts, approvals, delivery acceptance or installation specifications. Keep unresolved inputs explicit.

## Source change checks

Trace affected imports, callers, routes, templates, and focused tests with native repository searches and source reads before editing. Keep unresolved references explicit and follow Ryan's current verification instructions. Staging, commits, pushes, deployment, and publication require his explicit delegation of that action.
