# Ken Evidence Engineering (KEE)

**Author:** Xuân Văn  
**Alias:** Ken · [Author record](AUTHORS.md)

[Tiếng Việt](README.md) · [Install](docs/INSTALL.md) · [16 principles](skills/ken-evidence-engineering/references/PRINCIPLES.md) · [Benchmark](docs/BENCHMARK.md)

KEE was created to help AI agents stay focused on an actual task, change only what matters, avoid endless retries and demonstrate what really works. The 16 principles cover coding, research, testing, automation and coordination.

KEE is not a model. It is a method for guiding an AI. Install it as an Agent Skill or make it part of your project's standing Markdown instructions.

![Illustrative development workspace](assets/workspace.jpg)

*Created illustration, not benchmark evidence.*

## Evidence, not promises

One real Codex comparison, same task and model, 35 independent checks. This is a real terminal frame; identification hashes are hidden.

![Real Codex test output](assets/demo.gif)

[Watch or download the 20-second screen-recording excerpt](https://raw.githubusercontent.com/makadino97-sketch/ken-evidence-skill/main/assets/ken-comparison.mp4). The first section shows execution; the end holds the actual final output. No AI presenter or generated benchmark screenshot.

| Metric | Old rules | KEE |
|---|---:|---:|
| Independent tests | 35/35 | 35/35 |
| Input tokens | 216,160 | 108,931 |
| Cached input | 174,640 | 94,215 |
| Output tokens | 1,771 | 1,477 |
| Total tokens | 217,931 | 110,408 |
| Wall time | 47.094 s | 39.031 s |
| Code lines | 86 | 90 |

KEE reduced total tokens by **49.34%** and wall time by **17.12%** in this trial; it did not produce fewer lines. Separate Claude comparison against a summary of Lauren Tan's method: 24/24 each. Separate Dot old/new comparison: 35/35 each. These are limited results, not a guarantee of faster or bug-free work. [Full methodology](docs/BENCHMARK.md).

## Workflow

![KEE workflow](assets/workflow.en.svg)

![Illustrative code review](assets/review.jpg)

*Illustrative image, not a test screenshot.*

## Where KEE helps

- Coding: small changes, clear state contracts, idempotency and backwards compatibility.
- Quality: edge cases, adversarial tests, evidence and regression checks.
- Work: goal contracts, independent delegation, bounded iteration and accountable handoffs.
- Efficiency: context budgets and controlled latency/token measurements.
- Safety: preserve user authority, scope, data and stop controls.

Explore the [16 principles and examples](skills/ken-evidence-engineering/references/PRINCIPLES.md).

## Install

![KEE installation and activation flow](assets/install-flow.svg)

**Standing project rules** (preview first, then opt in):
```sh
python scripts/install_rules.py --project "/path/to/your/project" --kind codex --lang en
python scripts/install_rules.py --project "/path/to/your/project" --kind codex --lang en --apply
```
Choose codex, claude, gemini, cursor, or generic. The installer creates or appends a marked block, preserves existing instructions, and backs up existing files. For chat-only AI paste the [English compact prompt](skills/ken-evidence-engineering/references/PROMPT.en.md).

**Agent Skill:** copy the skill folder to your runner's supported location and ask it to use KEE. Read the [installation guide](docs/INSTALL.md) for supported formats and manual fallback. At the start of work, check that your AI has received the instructions. No tool can guarantee that every AI platform loads or obeys a Markdown file.

Run `python -B scripts/validate.py` and `python -B scripts/test_install_rules.py` to verify the package. No admin privileges, network request or paid API needed by KEE. User approval and existing safety rules remain mandatory. Native runtime validation on every AI is not claimed.

Version 0.1.1. Credits and sources: [docs/SOURCES.md](docs/SOURCES.md).
