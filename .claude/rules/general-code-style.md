---
paths:
  - "*.py"
  - "scripts/**/*.py"
  - "tests/**/*.py"
  - "projects/**/*.py"
---

# General Code Style

Default conventions for new and substantially modified Python code owned by the hub. These rules do not override the instructions of independent repositories mounted under `lib/`. Read those repositories' own `AGENTS.md` or `CLAUDE.md` and applicable rules before editing their code. Leave historical snapshots in `archives/` unchanged unless the task explicitly requires modifying them.

Prefer these conventions unless there is a concrete reason not to. Preserve established framework contracts, avoid unrelated refactors, and explain deviations in review.

- **Keep it simple.** Introduce abstractions, configuration options, and intermediate layers only to solve concrete current needs, not hypothetical future requirements.
- **Prefer stateless and immutable.** Favor pure functions and read-only inputs. Lifecycle objects may own mutable state, but ownership and mutation points must be explicit.
- **Initialize stable derived values once.** Compute them when dependencies become valid: at construction, setup, or an explicit lazy-initialization point. When inputs can change, define invalidation and recomputation rather than reusing stale results.
- **Keep functions and files manageable.** Aim for functions under roughly 100 lines and files under roughly 1,000 lines. These are prompts to review cohesion, not hard gates; do not mechanically split declarative definitions or add meaningless indirection.
- **Core functions read like pseudocode.** Make the orchestration and execution order obvious. Move details into cohesive, well-named helpers; reduce deep nesting and duplicate branches.
- **Prefer composition.** Use explicit composition or plain functions for new behavior. Use inheritance when a framework contract requires it or an established, cohesive abstraction justifies it.
- **Make interfaces explicit.** Annotate function parameters and return values, and choose names that convey purpose and data meaning. Prefix implementation details with an underscore while preserving genuine public and plugin interfaces.
- **Pass what the callee needs.** Prefer specific values over a large object. Use a configuration or context object for tightly coupled values or an established contract, and treat it as read-only unless mutation is part of that contract.
- **Use keyword arguments where they improve clarity.** Prefer keywords for internal calls with multiple or ambiguous arguments, especially boolean flags. Keep conventional positional arguments for mathematical, tensor, and framework APIs.
- **Keep imports explicit.** Prefer absolute imports at module level. Use local imports only for a concrete reason, such as an optional dependency or demonstrated startup cost, and say why. Use `TYPE_CHECKING` for type-only dependencies; do not hide avoidable dependency cycles behind local imports.
- **Remove obsolete designs.** For code under active development without compatibility commitments, remove unused entry points and configuration along with affected tests and documentation. Do not add unused legacy routes.
- **Implement shared behavior once.** Reuse mature upstream implementations and centralize common behavior. Keep framework differences in adapters rather than duplicating upstream logic or spreading special cases through orchestration code.
- **Keep resource lifecycles complete.** Avoid redundant scans, validation, computation, and service startup. Define cleanup for success, failure, and cancellation. Preserve correct cache identity and invalidation boundaries.
- **Keep user interfaces lean.** Provide direct entry points and reasonable defaults for common operations. Do not require users to maintain derivable information or duplicate configuration.
- **Keep internal experiment labels in the hub.** When preparing code, protocols, or documentation for a shared repository, use descriptive names rather than internal iteration labels such as v1/v2/v3. Keep experiment rounds and their history in the hub. Identify actual configurations with content hashes and Git commits.
- **Validate the affected behavior.** Run relevant tests after code changes and add integration validation when execution paths change. Update affected documentation. Distinguish untested behavior, mocked tests, small real runs, and full validation; skipped checks are not passes.
