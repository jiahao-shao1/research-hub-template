# Projects

Each project is organized around a research question and owns its context, task tracker, evidence, and project-owned configurations. Code lives in repositories registered in [lib/repos.yaml](../lib/AGENTS.md); a project may use several.

| Project | Status | Research scope | Where to start |
|---|---|---|---|
| [Example project](_template/README.md) | Template | Copy `_template/` to start a new project | [Tasks](_template/TASKS.md) |

Status values: **Active** (default target for new work), **Secondary**, **On hold** (resume only when asked), **Archived**.

## Add a Project

1. Copy the skeleton: `cp -r projects/_template projects/<project-id>`. Use a short, lowercase, hyphenated id.
2. Fill in `README.md` (research question, stage, repositories, where evidence lives) and `TASKS.md` (the authoritative tracker). Delete sections that do not apply.
3. Add project-specific agent rules to the project's `AGENTS.md`. Keep hub-wide rules in the root `AGENTS.md`.
4. Register any new code repository in `lib/repos.yaml` with its `remote_class`, and list this project under its `projects`.
5. Add a row to the table above.

## What a Project Entry Point Should Cover

- The research question, current stage, next steps, and the authoritative locations for context and tasks.
- The repositories in use, where experiment definitions live, and how to identify the code or definition version of each run.
- Where to find run records and results, keeping plans, execution status, and conclusions separate.

Start with Markdown, YAML, and links. If a code repository or experiment platform already maintains project context, tasks, or run records, link to it instead of duplicating it, and update the entry point when ownership moves.
