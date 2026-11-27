# YYYY-MM-DD: <Experiment Title>

## Question

<What decision will this experiment inform?>

## Acceptance Criteria (written before launch)

| Criterion | Threshold | Why this threshold |
|---|---|---|
| <metric> | <value> | <reason> |

## Provenance

| Item | Value |
|---|---|
| Repository and commit | `<repo>@<full-sha>` |
| Configuration | `configs/jobs/<experiment>/<file>.yaml` (sha256 `<hash>`) |
| Data | `<path or dataset id>` @ `<version>` |
| Protocol | <evaluation protocol, seeds, sample counts> |
| Environment | <image tag, driver, key library versions> |
| Compute | <cluster, GPU type verified from job spec, GPU count, wall time> |
| Job or run ids | `<id>` |

## Results

| Metric | Value | Evidence level | Source |
|---|---|---|---|
| <metric> | <value> | small-scale | `<log path or run id>` |

## Conclusion

<Pass or fail against the criteria above, what we learned, and the next step.>

## Amendments

<Append `### YYYY-MM-DD HH:MM: <change>` sections here. Never rewrite the sections above.>
