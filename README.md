# Research Hub Template

A hub-and-spoke workspace for running many research projects with AI coding agents (Claude Code, Codex, and similar) without mixing up context, code, or credentials.

The hub holds **navigation, rules, and evidence**. Code lives in independent repositories mounted under `lib/`, each with its own history, branches, and push rules. Agents start from one small entry file and load more context only when a task needs it.

```mermaid
flowchart LR
  subgraph HUB["research hub (this repository)"]
    direction TB
    ENTRY["AGENTS.md / CLAUDE.md<br/>always loaded, kept short"]
    INDEX["projects/README.md<br/>project index"]
    RULES[".claude/rules/<br/>loaded by situation"]
    KNOW["docs/knowledge/<br/>dated cross-project lessons"]
    REG["lib/repos.yaml<br/>registry + remote_class"]
    ENTRY --> INDEX
    ENTRY --> RULES
    ENTRY --> KNOW
    ENTRY --> REG
    INDEX --> PA["projects/alpha/<br/>README · AGENTS · TASKS<br/>notes/ · configs/ · kickoffs/"]
    INDEX --> PB["projects/beta/"]
    PA --> CARDS["kickoffs/&lt;team&gt;/status/*.md<br/>federated status cards"]
  end
  REG -. mounts .-> C1[("lib/model-code<br/>remote_class: internal")]
  REG -. mounts .-> C2[("lib/paper-site<br/>remote_class: public")]
  REG -. mounts .-> C3[("lib/agent-tools<br/>remote_class: private")]
  C1 --> H1[["internal git host only"]]
  C2 --> H2[["GitHub (public)"]]
  C3 --> H3[["private remote"]]
```

## Core principles

| Principle | What it means in practice |
|---|---|
| **Hub and spoke** | One hub indexes many projects. Each project keeps its own goals, task tracker, evidence, configs, and environment. Code is never copied into the hub; it is mounted from its own repository under `lib/`. |
| **Progressive disclosure for agents** | `AGENTS.md` is the only file every session reads. It points to the project index, which points to a project's README and tracker, which point to rules and knowledge files. Agents load the next layer only when the task calls for it, so context windows stay small and relevant. |
| **`remote_class` boundary safety** | Every mounted repository declares where it may be pushed: `public`, `private`, or `internal`. This is a safety field, not documentation. Internal code, data, and credentials never reach an external remote, even when they sit next to public repositories in the same tree. |
| **Evidence-first experiment tracking** | Every result records the actual repository and commit, config, data, protocol, and environment. Claims are labeled *unverified*, *simulated*, *small-scale*, or *fully verified*. Only checks that ran and passed count. |
| **Federated status cards** | When several agent sessions work on one effort, each lead owns one status card of 20 lines or fewer. The coordinator reads the cards instead of interrupting the leads. Cards hold current state; history lives in Git. |
| **Sanitize before publishing** | `scripts/audit_sanitization.py` scans tracked files and commit metadata for private names, emails, IP addresses, private paths, and secrets, and exits non-zero on any hit. |

## Layout

```text
research-hub/
├── AGENTS.md                  # Entry point for every agent session (CLAUDE.md imports it)
├── CLAUDE.md                  # One line: @AGENTS.md
├── .claude/rules/             # Situation-specific rules, loaded on demand
│   ├── general-code-style.md  #   Python conventions for hub-owned code
│   └── compute-infra.md       #   Cluster / GPU / job-submission rules (fill in your own)
├── projects/
│   ├── README.md              # Project index and how to add a project
│   └── _template/             # Copy this to start a project
│       ├── README.md          #   Research question, stage, repositories, where evidence lives
│       ├── AGENTS.md          #   Project-specific agent rules
│       ├── TASKS.md           #   The authoritative task tracker
│       ├── notes/             #   Dated research notes and experiment records
│       ├── configs/           #   IDE and job definitions owned by the project
│       ├── docs/knowledge/    #   Project-specific troubleshooting and design decisions
│       └── kickoffs/_template/  # Multi-agent team charter + status/ cards
├── lib/
│   ├── AGENTS.md              # Registration, mounting, and push-boundary rules
│   └── repos.yaml.example     # Registry schema; copy to repos.yaml
├── docs/knowledge/            # Cross-project lessons: ## YYYY-MM-DD: Title
├── archives/                  # Manifests for retired code kept for reproduction
├── scripts/audit_sanitization.py
└── .github/workflows/sanitize.yml
```

## How an agent loads context

| Layer | Loaded when | Files |
|---|---|---|
| 0 | Every session | `AGENTS.md` (via `CLAUDE.md` for Claude Code) |
| 1 | A project is chosen | `projects/README.md`, then that project's `README.md`, `AGENTS.md`, and `TASKS.md` |
| 2 | The task touches a specific situation | One file under `.claude/rules/` (for example `compute-infra.md` before submitting a job) |
| 3 | A known problem recurs | The dated entry in `docs/knowledge/` or `projects/<id>/docs/knowledge/` |
| 4 | Code changes | The target repository's own `AGENTS.md` / `CLAUDE.md` and contribution guide, under `lib/<repo>/` |

Keep each layer short and make every file reachable from the layer above. A knowledge file that nothing links to is never read.

## Quickstart (5 minutes)

```bash
# 1. Create your hub from this template (or click "Use this template" on GitHub).
git clone <your-fork-url> research-hub && cd research-hub

# 2. Register the code repositories you work with.
cp lib/repos.yaml.example lib/repos.yaml
$EDITOR lib/repos.yaml                       # one entry per repository, each with remote_class
ln -sfn ../../my-model-code lib/my-model-code   # mount an existing checkout

# 3. Start your first project.
cp -r projects/_template projects/my-project
$EDITOR projects/my-project/README.md projects/my-project/TASKS.md
$EDITOR projects/README.md                   # add a row to the project table

# 4. Describe your compute environment (skip if you only work locally).
$EDITOR .claude/rules/compute-infra.md       # replace <cluster-a>, <gpu-pool>, <job-cli>

# 5. Add your private denylist and audit before every push.
printf 'my-company\nmy-username\ninternal-project-codename\n' > .sanitize-denylist.local.txt
python3 scripts/audit_sanitization.py
```

Then open the hub in your agent and say, for example, "Pick up the next task in my-project." The agent reads `AGENTS.md`, finds the project, reads its tracker, and loads only what that task needs.

Optional pre-push hook:

```bash
printf '#!/bin/sh\nexec python3 scripts/audit_sanitization.py --require-denylist\n' > .git/hooks/pre-push
chmod +x .git/hooks/pre-push
```

## Repository boundaries with `remote_class`

```yaml
- id: model-code
  path: lib/model-code
  remote_class: internal      # never pushed outside the internal git host
  contribution: independent-repository-pr
  projects: [alpha]
```

| `remote_class` | May be pushed to | Typical content |
|---|---|---|
| `public` | Any remote, including public GitHub | Papers, project sites, open-source tools |
| `private` | Private remotes you control | Personal tooling, unpublished drafts |
| `internal` | Only the organization's internal git host | Team frameworks, internal data pipelines, anything with internal names |

Agents check this field before every push. Mount points are gitignored, so the hub never commits another repository's files. See [lib/AGENTS.md](lib/AGENTS.md).

## Evidence levels

| Level | Meaning |
|---|---|
| **Unverified** | Planned, reasoned about, or reported by a tool but not checked |
| **Simulated** | Exercised with mocks, fixtures, or dry runs |
| **Small-scale** | Ran for real on a reduced setup (few samples, one GPU, short run) |
| **Fully verified** | Ran for real at the intended scale, with the result re-read from its source |

Experiment records in `projects/<id>/notes/` state the level next to every number. See [the experiment record template](projects/_template/notes/EXPERIMENT_TEMPLATE.md).

## Federated status cards

When one coordinator works with several long-running agent sessions, each lead keeps a card at `projects/<id>/kickoffs/<team>/status/<role>.md`:

```markdown
# Infra Lead Status Card
- **Updated**: 2026-01-15 14:20 UTC
- **Owns**: shared GPU pool, long-running jobs, storage cleanup
- **Now**: 16/16 eval workers queued on <gpu-pool>; waiting for first heartbeat
- **Hard numbers** (level, evidence):
  - Smoke eval 5/5 pass (small-scale, commit `abc1234`, job `<job-id>`)
- **Resources held**: 0 GPUs running, 16 queued
- **Decisions needed** (default HOLD): none
- **Next**: release the old pool once the new one reports healthy
```

Rules: one writer per card, 20 lines or fewer, overwrite in place, cite evidence for every number. See [the kickoff template](projects/_template/kickoffs/_template/README.md).

## Publishing safely

`scripts/audit_sanitization.py` runs two layers of checks:

1. **Built-in generic rules**: email addresses (except `noreply` and `example.*` addresses), IPv4 literals (private, CGNAT/Tailscale, and public), home-directory and mounted-volume paths, and common API key and token formats.
2. **Your private denylist**: one term per line in `.sanitize-denylist.local.txt` (gitignored) or files passed with `--denylist`. Matching is a case-insensitive substring search over file contents, file paths, and commit metadata.

The denylist stays out of the repository on purpose: a public list of forbidden internal names would itself leak them. In CI, store the list as a secret; the bundled workflow writes it to the local file before running the audit.

## Customizing

- Using Codex or another agent? `AGENTS.md` is the canonical entry point; `CLAUDE.md` only imports it. Tell agents without automatic rule loading to read files under `.claude/rules/` explicitly.
- Add rules sparingly. Each rule file should answer "what do I read in situation X" and link to the knowledge entry that explains why.
- Record cross-project lessons in `docs/knowledge/` using the `## YYYY-MM-DD: Title` format with Problem, Solution, Lesson, and Files sections.

## License

[MIT](LICENSE)
