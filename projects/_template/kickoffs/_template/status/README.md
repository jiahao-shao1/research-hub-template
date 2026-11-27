# Federated Status Cards

One card per lead, at `status/<role>.md`. A card answers "what is true right now" for the coordinator and the human in under a minute.

## Rules

1. **One writer per card.** Only the owning lead edits its card. Others read it.
2. **20 lines or fewer.** If it does not fit, it belongs in a report linked from the card.
3. **Overwrite in place.** The card holds current state, not a log. Git history is the log.
4. **Every number cites evidence and level.** Commit, job id, log path, or record, plus unverified / simulated / small-scale / fully verified.
5. **Decisions default to HOLD.** List what needs a human decision; nothing in that list proceeds until decided.
6. **Update on state change**, and at least at every check-in interval the charter sets.

## Card Format

```markdown
# <Role> Status Card
- **Updated**: YYYY-MM-DD HH:MM <tz>
- **Owns**: <scope boundary, one line>
- **Now**: <the single thing in progress>
- **Hard numbers** (level, evidence):
  - <metric>: <value> (<level>, `<commit or job id>`)
- **Resources held**: <GPUs running / queued, storage, nodes>
- **Decisions needed** (default HOLD): <items, or "none">
- **Next**: <the next concrete step and its trigger>
```

Larger reports go next to the cards as `status/<topic>_report_<YYYYMMDD>.md` and are linked from the owning card.
