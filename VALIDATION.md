# Verification record

## Local checks performed

- 7 Node behavioral tests passed with `node --test test_demo.cjs`.
- Five Python tests passed with `python3 -m unittest -v`. They check both thresholds, the T18 miss, urgency precedence, label independence and invalid inputs.
- `python3 reproduce.py` reproduced both baseline rows.
- demo/engine.js, demo/app.js and demo/data.js passed `node --check`.
- Scenario data and test assertions are synthetic; no external service was exercised.

## Coverage and limits

Tests exercise the decision engine and workflow state transitions described in DEMO_GUIDE.md. They do not drive a real browser or establish complete UI, accessibility, security or production coverage.

## Manual acceptance checklist

- [ ] Open demo/index.html in a current desktop browser and follow the walkthrough.
- [ ] Navigate controls using only the keyboard.
- [ ] Check the layout at a narrow mobile width.
- [ ] Save two different snapshots and inspect the JSON download.
- [ ] Trigger the documented invalid-input or failure state and verify its explanation.

The manual review is separate from the automated checks above.
