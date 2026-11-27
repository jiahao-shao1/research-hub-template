# Repository Maintenance in lib/

`lib/` mounts independent repositories that the hub navigates to: codebases that research projects run on, shared agent tooling, and maintained automation services. `lib/repos.yaml` (copied from [repos.yaml.example](repos.yaml.example)) is the source of truth for mounts and push restrictions. Code repositories list `projects`, agent tools declare `loaded_as`, and automation services declare `service_runtime`.

## Boundaries for Mounted Repositories

- **`remote_class` is a push restriction, not documentation.** Check it before every push:

  | `remote_class` | Allowed remotes |
  |---|---|
  | `public` | Any remote, including public hosting |
  | `private` | Private remotes you control; never public hosting |
  | `internal` | Only the organization's internal git host; never any external remote |

  Never push an `internal` repository to an external host, even when `public` repositories sit in the same tree. `remote_class` cannot be derived from `contribution`, which says how to contribute, not where code may go.
- Edit, test, and commit in a branch or worktree of the target repository, then push to that repository's own remote. Keep changes to mounted repositories out of hub commits.
- Use a pull request for shared and team repositories. Do not push directly to their main branches.
- Mount existing checkouts under `lib/` so that each repository has a single source of truth. Point skill or plugin symlinks directly at their checkouts rather than through `lib/`.

## Where to Make Changes

Before editing code, read the target repository's `AGENTS.md` or `CLAUDE.md` and contribution guide. Keep a routing table here so agents can find the right repository quickly:

| Purpose | Entry point |
|---|---|
| Model training framework | `lib/<training-repo>` |
| Offline evaluation | `lib/<eval-repo>` |
| Data pipelines | `lib/<data-repo>` |
| Agent skills and tooling | `lib/<agent-tools-repo>` |

## Register a Repository

Register a repository only when there is evidence of use: a code repository needs a project that uses it, a tool needs a valid `loaded_as` value, and an automation service needs evidence of ongoing maintenance plus a `service_runtime` value. Mounts manage code only; keep credentials, tokens, and runtime state in each tool's local runtime directory. Do not mount a repository that contains plaintext credentials, because mounting exposes them to every agent search in the hub.

1. Confirm the repository has an independent checkout and can push to its own remote.
2. Mount it: `ln -sfn ../../<repo> lib/<name>` for a symlink, or place the checkout at `lib/<name>`.
3. Add a `repos.yaml` entry with the required `remote_class`, plus `projects`, `loaded_as`, or `service_runtime`.
4. Confirm the mount is ignored: `git check-ignore lib/<name>`. The template's `.gitignore` ignores everything under `lib/` except this file and the example registry. If you narrow that rule, note that a trailing-slash pattern (`/lib/<name>/`) never matches a symlink; use `/lib/<name>` in `.git/info/exclude` for symlinked mounts.
5. Record `checkout_commit_at_mount` as provenance only. It is not a pin and does not stand in for the version an experiment used; experiments record their own commits.

## Worktree and Bare Repository Layout

- Repositories developed on several branches in parallel use `<repo>/<repo>.git` (bare) plus one worktree per branch, named after the branch with slashes replaced by hyphens. `lib/<repo>` points at the worktree used for job submission.
- Before converting a checkout to the bare layout or deleting an old checkout, run `diff -rq` between old and new trees and review the output. The diff reports initialized submodules missing from the new worktree.
- Before moving a mount, save `git worktree list` as a baseline. After moving, run `git worktree repair` and check each branch and `HEAD`.
