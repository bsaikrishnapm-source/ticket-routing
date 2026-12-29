# When should a support ticket go to a person?

[**Open the demo**](https://bsaikrishnapm-source.github.io/ticket-routing/demo/) · [Release memo](EVALUATION.md) · [Walkthrough](DEMO_GUIDE.md) · [Validation](VALIDATION.md)

*Independent product case study by Sai Krishna Banda · Synthetic data*

**Keep an agent in the loop.** The stricter routing policy gets all four selected queues right. One of those four tickets still needs immediate attention. A customer reporting a swollen battery could land in the right queue and wait too long.

[Product requirements](PRD.md) · [20 labeled cases](data/cases.json)

## Why accuracy alone misleads

The baseline sends tickets with an urgency flag to a person and accepts the predicted queue for other tickets at or above the selected threshold. These are authored scores for a fictional service desk.

| Threshold | Accepted | Correct queue | Wrong queue | Missed urgency |
| --- | --- | --- | --- | --- |
| 0.90 | 9 of 20 | 7 of 9 | 2 | 1 |
| 0.95 | 4 of 20 | 4 of 4 | 0 | 1 |

## Inspect ticket T18

Set **Urgency override** to **Original baseline** and the threshold to **0.95**. Evaluate, then enable the override and evaluate again. T18 moves to human review. Three suggestions remain and a person confirms each assignment.

The override uses hand-written phrases. It can miss new wording or overreact to a negation. Before a live pilot I would test a separate, independently labeled set, measure missed emergencies and unnecessary escalations, and confirm that the urgent queue has an accountable owner. The [open evaluation issue](https://github.com/bsaikrishnapm-source/ticket-routing/issues/1) tracks that work.

## Reproduce the analysis

From a local copy of this repository, run the Python baseline and JavaScript checks with Python 3 and Node.js 20+. Both use built-in libraries.

```sh
python3 reproduce.py
python3 -m unittest -v
node --test test_demo.cjs
python3 export_data.py --output exports
```

The last command writes the scenario inputs to CSV and replaces matching exports. For offline use, open [demo/index.html](demo/index.html) with the rest of the folder intact. The simulation runs locally and resets on refresh.

[Python analysis](reproduce.py) · [Browser logic](demo/engine.js) · [All case studies](https://github.com/bsaikrishnapm-source/bsaikrishnapm-source/blob/main/PORTFOLIO.md) · [Sai Krishna Banda](https://github.com/bsaikrishnapm-source)
