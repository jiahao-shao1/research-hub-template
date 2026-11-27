# Archives

Historical implementations retired from day-to-day use but kept so past results can be reproduced. Archive status applies to code maintenance only; the original experiment conclusions and acceptance criteria still stand.

| Archive | Contents | Source commit | Restore with |
|---|---|---|---|
| [example-pipeline · YYYY-MM-DD](example-pipeline-YYYY-MM-DD/README.md) | <n> scripts, configs, and docs, with <n> tests and fixtures | `<sha>` | `git show <sha>:<path>` or the archive's own instructions |

Load, import, or run archived material only to reproduce historical work.

## Archive Manifest Format

Each archive directory has a `README.md` with:

- **Why it was archived** and what replaced it, with a link to the current tool.
- **Source**: the repository and the last commit where the code was live.
- **Inventory**: every file with its original path, so references in old notes still resolve.
- **Dependencies**: environment, data paths, and versions needed to run it again.
- **Restoration**: the exact steps to reproduce a named historical result, and the evidence level of the last successful reproduction.
- **Results that depend on it**: links to the notes whose numbers came from this code.
