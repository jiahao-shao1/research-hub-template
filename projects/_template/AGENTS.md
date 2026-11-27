# <Project Name>: Agent Rules

Read this after the root `AGENTS.md`. These rules apply only inside `projects/<project-id>/` and the repositories this project uses.

## Context Loading

1. Read [README.md](README.md) for the research question and where things live.
2. Read [TASKS.md](TASKS.md) and pick up the task you were asked to do. Do not start unlisted work without asking.
3. Load notes, configs, and knowledge files only when the task needs them.

## Project Rules

- **Evidence**: every number in a note or status card cites its source (commit, job id, log path, or record) and its evidence level.
- **Experiments**: write the experiment record from [notes/EXPERIMENT_TEMPLATE.md](notes/EXPERIMENT_TEMPLATE.md) before launching, with the acceptance criteria filled in. Criteria are fixed once results arrive; to change the plan, append a new dated section.
- **Code**: change code in the owning repository under `lib/`, on a branch or worktree. Keep only project-owned configs in this directory.
- **Teams**: when several agent sessions work together, follow the charter in `kickoffs/<team>/README.md`. Each lead writes only its own status card.

## Project-Specific Constraints

- <Add constraints that only apply here, for example data that must never leave a cluster, or evaluation protocols that must not change.>
