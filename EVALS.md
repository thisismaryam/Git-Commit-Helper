# Evaluation results

Fill in the placeholders after real runs are recorded in `evals/log.jsonl`. Do not enter estimates or results from unrun cases.

| Metric | With skill | Without skill |
|---|---|---|
| Fired when it should | N/M | N/M |
| Fired when it should not | N/M | N/M |
| Answers passed | N/M | N/M |

“Fired when it should” counts the cases marked to trigger where the skill actually triggered; this is a trigger-recall measure. “Fired when it should not” counts the near-miss cases marked not to trigger where it triggered anyway; fewer such cases indicate better selectivity. “Answers passed” counts evaluated answers that met the pass criteria for the applicable run condition. Fill in the N/M values only after the actual run outcomes have been recorded and checked.
