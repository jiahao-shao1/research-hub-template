# <Team Name> Kickoff (YYYY-MM-DD)

Copy this directory to `kickoffs/<team>_<YYYYMMDD>/` when several agent sessions work on one effort. This file is the team charter and the coordination source of truth. All times use `<timezone>`.

**Goal**: <one or two sentences on what the team must deliver and by when.>

## Coordination Model

- A **sync** session talks with the human and records decisions. It does not dispatch or execute work.
- A **coordinator** (ops leader) assigns work, owns the board and shared compute, and routes evidence. It does not investigate, debug, or run experiments itself.
- **Domain leads** own one area each and may dispatch their own workers within their resource grant.
- Each lead writes **only its own** card in [status/](status/README.md). The coordinator reads cards instead of interrupting leads, and merges decisions into this charter.
- Standards come before results. Each lead writes its plan and acceptance criteria in its section below before starting. To change a plan, append a new timestamped section; never overwrite criteria after results arrive.

## Roles

| Role | Owns | Does not touch |
|---|---|---|
| sync | Discussion with the human; recording decisions | Dispatch, technical execution |
| ops | Assignment, board, shared compute and long runs, evidence routing | Investigation, debugging, experiments, code |
| infra | Images, pools, storage, environment verification | Training data, scoring definitions |
| <domain-lead> | <scope> | <out of scope> |

## Addresses

| Role | Session or thread id | Model | Worktree |
|---|---|---|---|
| sync | `<id>` | `<model>` | `<path relative to your workspace>` |
| ops | `<id>` | `<model>` | `<path>` |

## Resource Grants

| Role | GPUs (running / queued max) | Storage quota | Granted by, when |
|---|---|---|---|
| ops | `<n>` / `<n>` | `<size>` | sync, YYYY-MM-DD HH:MM |

## Plans and Acceptance Criteria

### <role>: <plan title> (YYYY-MM-DD HH:MM)

<Plan, acceptance criteria, and where its records will live (`kickoffs/<part>_<YYYYMMDD>/`).>
