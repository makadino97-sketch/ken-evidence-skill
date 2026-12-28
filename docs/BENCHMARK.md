# Benchmark / Bằng chứng thực nghiệm

Date: 2026-12-28. Three distinct experiments, not a pooled benchmark.

## 1. Claude: Lauren Tan summary vs Ken
Same Claude Sonnet model, separate chats, simulated offline coding task, same six public and 18 independent hidden cases. Both 24/24 final; before fixes both 3/6 public. This compares a summarized interpretation, not an official implementation endorsed by Lauren Tan. No verified token comparison.

## 2. Dot: old vs new
Separate cloud agent sessions on the same model. Four synthetic functions, five public + 30 hidden checks. Both 35/35. Not Codex PC, no verified token counts.

## 3. Codex on PC: old rules vs KEE compact
One run per arm, same model and task, isolated source copies, independent 5 public + 30 hidden tests, restricted file scope. Old rule bundle 33,877 bytes; KEE tested Vietnamese core 635 bytes. Each arm changed only solution.py and exited 0. No production work or actual transactions. Both 35/35.

| Metric | A old | B KEE |
| --- | ---: | ---: |
| Input tokens (includes cached) | 216160 | 108931 |
| Cached input | 174640 | 94215 |
| Uncached input | 41520 | 14716 |
| Output | 1771 | 1477 |
| Total input + output | 217931 | 110408 |
| Wall time seconds | 47.094 | 39.031 |
| Lines | 86 | 90 |
| Bytes | 2894 | 2982 |

Total token reduction = (217931−110408)/217931 = **49.34%**. Time reduction = (47.094−39.031)/47.094 = **17.12%**. Uncached input reduction 64.56%; output reduction 16.60%. These are counts, not bill estimates. Cache, task, order, prompt length and model may influence results; no repeated randomized order or held-out production tasks. There is no proof of general superiority, zero bugs, portability or code quality outside the checks. KEE generated 4 more lines.

## Replication workflow
Create two isolated copies, lock same public and independently prepared hidden tests, use the exact same model and constraints, load only arm-specific rules, record input incl cache/output/time/diff, compare independent results. Alternate order, repeat at least 3 runs per workload, report median and variation. Preserve private rules, raw logs and account data locally. Use synthetic task from `benchmarks/task.md` and public tests; create independent hidden tests without exposing them to the agent. The original private rule bundle and raw logs are intentionally omitted. The published package adds references and safety wrappers beyond the exact 635-byte prompt, so these counts do not establish bundled-skill runtime performance.

The included benchmarks/solution.py is the tested reference output, not a blank challenge. Run from benchmarks: python -B -m unittest -v test_public.py. For fair independent comparison, replace solution.py with identical empty function stubs in both isolated arms; do not supply the reference or hidden answers to either agent.

The revised public clip is a 20-second excerpt: 12 seconds of actual execution and 8 seconds held on a real final screen with identifying hash lines masked. It is not a continuous recording or the hidden test grader; the numeric test report is separate.
