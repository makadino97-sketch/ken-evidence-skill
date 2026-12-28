# KEE Agent · Ken Evidence Engineering
> **Get it right. Keep it lean. Prove it.** 🚀

[Tiếng Việt](README.md) · [Installation](docs/INSTALL.md) · [16 principles](skills/ken-evidence-engineering/references/PRINCIPLES.md) · [Benchmark](docs/BENCHMARK.md)

![KEE Agent](assets/hero.svg)

KEE Agent is an independent agent skill developed by **Ken**, not a new AI model or computer-control product. It turns a task into acceptance criteria, limited changes, adversarial checks and evidence-based handoff.

## What it helps with
- **Coding:** small diffs, explicit invariants, defensive inputs, compatibility and idempotency.
- **Work:** acceptance contracts, bounded iteration, independent delegation, clear blockers and evidence.
- **Efficiency:** compact core instructions, optional references, controlled token and latency measurement.
- **Security:** user-controlled authority and stop, permission checks, safe handling of data and secrets.
- **Learning:** scoped validated lessons, not automatic memory synchronization or model training.
- **Quality:** distinguish a passing build, unit test, integration test and live behavior.

![Workflow](assets/workflow.svg)

## Observed results
![Benchmark](assets/benchmark.svg)

A single controlled Codex run: both versions passed 35/35 independent tests; KEE used 110,408 total tokens versus 217,931 (−49.34%, including cached input) and 39.031s versus 47.094s (−17.12%). The old rules produced 86 lines versus 90. On the prior Claude comparison with Lauren Tan's summarized method both passed 24/24; in a separate Dot old/new trial both passed 35/35. These are limited tests, not universal claims. [Full breakdown and replication guide](docs/BENCHMARK.md).

![Video preview](assets/preview.jpg)

[▶ Watch/download the real Codex comparison video](assets/ken-comparison.mp4). Vietnamese narration and captions; sensitive footage blurred. Presenter lip sync is sentence-level, not a technical benchmark.

## Install and use
Download the ZIP or clone this repository. Copy `skills/ken-evidence-engineering` into the project's supported skill directory (Codex .agents/skills; Claude Code .claude/skills; consult [installation guide](docs/INSTALL.md) for Cursor and others). For plain chat environments paste the [English prompt](skills/ken-evidence-engineering/references/PROMPT.en.md). Ask: “Use ken-evidence-engineering to fix this bug; prove the acceptance criteria with tests and report limitations.” Existing authorization and security rules remain mandatory.

No automatic installs, infrastructure, network, secrets or operating-system privileges. Skill-format compatibility does not mean runtime testing on every AI has passed.

Validate locally with `python -B scripts/validate.py`. Read [sources and attribution](docs/SOURCES.md).
