# Compute Infra Rules

Read this file before running commands on remote nodes, submitting jobs, choosing storage paths, or moving data between clusters. Replace every `<placeholder>` with your own environment and delete rules that do not apply.

| Placeholder | Meaning | Example value to replace it with |
|---|---|---|
| `<cluster-a>`, `<cluster-b>` | Clusters or job platforms you submit to | The platform's cluster identifiers |
| `<gpu-pool>` | A quota group or partition | The pool name your jobs request |
| `<job-cli>` | The command-line client for job submission | Your scheduler's CLI |
| `<node-tool>` | How agents run commands on interactive nodes | SSH alias, MCP server, or remote-exec tool |
| `<shared-storage>` | Cluster-wide persistent storage root | A mount point documented by your platform |
| `<object-store>` | Object storage used for cross-cluster transfer | Bucket or prefix |
| `<workstation>` | A local GPU machine reached by SSH alias | Its SSH alias, never its IP |

## Where to Look

Keep operational detail in skills or tool documentation and route to it from here. This table is the routing layer; it should stay short.

| Situation | What to read |
|---|---|
| Run commands on a node, inspect GPUs, reconnect a tunnel, or renew an expired login | The `<node-tool>` documentation. Use its health-check commands first. |
| Run a command lasting over one minute or start a server | Launch it in a named `tmux` session with output piped to a log file and a completion marker. Never run long jobs in the foreground of an agent tool call. |
| Sync code to a node | Push from the local checkout and pull on the node through Git. Confirm both sides report the same `HEAD`. Do not sync uncommitted work with ad-hoc copies. |
| Choose a storage path, write training outputs or checkpoints | `<shared-storage>` conventions for your platform. Never write checkpoints to a container's ephemeral disk. |
| Create, restart, or register an interactive development node | The platform's IDE or interactive-node guide. Record node registrations in a local, gitignored file. |
| Submit a job or write its command | The `<job-cli>` constraints first, then the job-ops notes for ports, watchers, and jobs stuck in a running state. |
| Transfer data across clusters | The `<object-store>` relay procedure. Verify transfers by reading back sizes and checksums. |

## Operating Rules

- **Submit jobs as soon as GPUs are needed, even when the cluster is full.** A queue position is a resource; the job can start as soon as earlier jobs finish. If the setup is untested, have the job pull the latest script at startup and exit immediately if dependencies are missing. Skip submission only when the platform forbids it.
- **List retired clusters explicitly.** When a cluster is retired for your workloads, record it here (`<cluster-b> is retired as of <date>`), keep its nodes stopped, and submit nothing new there. Ask the owner before touching data that remains on it.
- **Use one worktree per branch for repositories developed in parallel.** Keep a bare repository plus one worktree per branch. Enter the specific worktree. Never run `git checkout` in a shared worktree or switch branches under a running task; another session may be reading it. Create new worktrees with `git worktree add <root>/<branch-with-slashes-as-hyphens> <branch>`.
- **Run node-wide frameworks from only one session per node.** Some training launchers kill every matching process or stop every cluster service on the node at startup, which terminates other sessions' jobs. Check `tmux ls` and the framework's job list first; choose another node or wait if someone else's task is running.
- **A job that never had a pod is probably queued, not lost.** Many platforms have a group-level queue that the pool-wide queue listing does not show. A job can have Created events, appear in no list, and report no pods. Keep the submission in place; resubmitting resets its queue position. This diagnosis applies only if the job **never had a pod**. For a job that started and then stopped, read the platform's error field and distinguish an automatic low-utilization stop, a manual stop, and a crash before deciding to resubmit.
- **Do not trust GPU display names.** `nvidia-smi` can report a marketing or virtualized name that differs from the actual hardware. Use the platform's job spec as the source of truth and record which one you checked.
- **Verify resource-type fields after every submission.** Some schedulers match resource types case-sensitively and silently fall back to a different GPU type on a mismatch. After a job leaves the queue, confirm the requested and granted GPU type in the job description, then confirm `nvidia-smi` on the pod before marking it ready.
- **Respect local hardware limits.** On `<workstation>`, use at most `<N>` GPUs at once if the power or cooling budget requires it. Reach it through its SSH alias, since DHCP may change its address.
- **Verify identity routing after submission.** If different clusters require different accounts or project IDs, route them in tooling rather than by hand, and check the account or project ID in the job description after every submission.

Record the incident behind each rule in `docs/knowledge/` and link it here, so future agents can tell when a rule no longer applies.
