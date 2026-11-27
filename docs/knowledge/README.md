# Shared Knowledge

Cross-project lessons: troubleshooting findings, infrastructure behavior, and working practices that apply to more than one project. Project-specific findings go in `projects/<id>/docs/knowledge/`.

Dates, versions, and environments in these entries keep their original scope. A fix that worked verifies the environment it was tested in, not every environment.

## Entry Format

Group entries by topic, one file per topic. Add new entries at the top of the file:

```markdown
## YYYY-MM-DD: Short Title

**Problem**: the observable symptom and its impact.
**Solution**: what fixed it, with the exact command or setting.
**Lesson**: the rule to follow next time, and when it stops applying.
**Files**: paths that changed or that a reader should open.
**Commit**: `<sha>` (only when there is an actual commit)
```

When a lesson becomes a standing rule, add a one-line rule to `AGENTS.md` or the relevant `.claude/rules/` file and link back to the entry, so the rule keeps its reason.

## Index

- [Verification Discipline](verification-discipline.md): confirm that an operation actually took effect by reading back state from its source, not from the tool's success message (2026-01-10).
