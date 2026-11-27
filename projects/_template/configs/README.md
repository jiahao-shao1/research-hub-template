# Configs

IDE and job definitions owned by this project. Framework defaults and official recipes belong in their own repositories; this directory holds only what this project launches.

```text
configs/
├── ide/                      # Interactive development node definitions
│   └── <purpose>-<gpu>-<n>g.yml
└── jobs/
    └── <experiment>_<YYYYMMDD>/  # One directory per experiment
        ├── <job>.yml         # The exact file submitted
        └── README.md         # What it runs, which note it belongs to
```

## Rules

- Commit the exact file that was submitted. Record its content hash and the job id in the experiment note.
- Use placeholders or environment variables for credentials. Never commit tokens, keys, or account passwords.
- Keep cluster-specific values (pool names, resource types, image tags) explicit in the file, and check them against [compute-infra.md](../../../.claude/rules/compute-infra.md) before submission.
- Have untested jobs pull the latest launcher at startup and exit early when dependencies are missing, so a queue position is never wasted on a known-bad setup.
