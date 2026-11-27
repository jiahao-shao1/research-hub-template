# Verification Discipline

How to confirm that work actually happened. Each entry records a case where a success signal was wrong.

## 2026-01-10: `git push` Reported Success but the Remote Did Not Move

**Problem**: An agent committed and pushed a fix, and `git push` printed a normal success line. A teammate's job then failed because it ran the old code. The remote branch still pointed at the previous commit: a stale lock file on a network filesystem had left the local commit incomplete, and the push sent nothing new. The success message described the push command, not the state of the remote.

**Solution**: After every push that another process depends on, compare the local and remote commit ids:

```bash
git rev-parse HEAD
git ls-remote origin refs/heads/<branch>
```

Proceed only when both print the same id. If they differ, check `git status` and look for leftover `index.lock` files before retrying.

**Lesson**: Verify an operation by reading back the state it was supposed to change, from the authoritative source, before reporting it done. Tool exit codes and success messages are necessary but not sufficient. Apply the same rule to job submission (read the job description), file transfers (read back sizes and checksums), and metrics (re-read the stored values, not the printed summary).

**Files**: `AGENTS.md` (verification rule), `.claude/rules/compute-infra.md` (post-submission checks)
