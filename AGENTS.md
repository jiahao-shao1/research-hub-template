# Research Hub

This repository is the starting point for navigating research projects and loading their context. Each project maintains its own goals, tasks, evidence, code, and environment. Load only the context the current task needs.

## Starting a Task

1. Choose a project from [projects/README.md](projects/README.md) and read its `README.md`, `AGENTS.md`, and authoritative task tracker (`TASKS.md` unless the project names another). Keep work within the chosen project. Resume paused projects only when asked.
2. Before changing code under `lib/`, enter the target repository and read its own `AGENTS.md` or `CLAUDE.md` and contribution guide. Follow that repository's conventions, not the hub's. See [lib/AGENTS.md](lib/AGENTS.md) for registration and mounting rules.
3. Identify the target repository, branch or worktree, test entry point, and commit destination before making changes.
4. For historical reproductions, start with the manifests in [archives/README.md](archives/README.md). Import archived code only when the task calls for it.

## Repository Boundaries

- Commit hub documentation and project-owned IDE and job configurations to this hub. Commit framework code, default recipes, and tests to the repositories that own them. For shared or team repositories, work in a branch or worktree and open a pull request.
- Check `remote_class` in `lib/repos.yaml` before every push. `internal` repositories go only to the internal git host; `private` repositories go only to private remotes; only `public` repositories may reach public hosts. Keep internal code, data, names, and credentials off external remotes.
- Before publishing this hub or any `public` repository, run `python3 scripts/audit_sanitization.py` and fix every hit.
- Preserve other people's uncommitted and untracked work, as well as historical backups.

## Development and Documentation

- Read [General Code Style](.claude/rules/general-code-style.md) before editing Python code owned by the hub. Verify code changes with the owning repository's lint and test entry points. For documentation changes, check links, scope, and factual accuracy.
- Explain the approach and impact before introducing new features, architecture changes, new dependencies, strategy changes, or large compute allocations.
- Record the actual repository and commit, configuration, data, protocol, and environment version for every experiment. Label results as unverified, simulated, small-scale, or fully verified. Count only checks that ran and passed. Keep sources and key figures in research notes.
- Write established troubleshooting findings and design decisions in the relevant project's `docs/knowledge/`. Record cross-project lessons in [docs/knowledge/](docs/knowledge/README.md) under `## YYYY-MM-DD: Title` with Problem, Solution, Lesson, and Files sections. Include a Commit line only when there is an actual commit.
- Keep `*.local.md` and `*.private.md` out of the repository. They hold machine-specific or personal notes.

## Situation-Specific Rules

Agents that do not load `.claude/rules/` automatically should read the matching file explicitly.

| Situation | Read |
|---|---|
| Editing hub-owned Python code | [.claude/rules/general-code-style.md](.claude/rules/general-code-style.md) |
| Running commands on remote nodes, submitting jobs, choosing storage, or moving data between clusters | [.claude/rules/compute-infra.md](.claude/rules/compute-infra.md) |
| Coordinating several agent sessions on one effort | The project's `kickoffs/<team>/README.md` and [the kickoff template](projects/_template/kickoffs/_template/README.md) |
