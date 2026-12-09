# Contributing to Grid Flex

Grid Flex is a synthetic factory energy-planning prototype. It solves modeled schedules; it does not control physical equipment, operate a live SCADA system, or guarantee actual cost or emissions savings.

## Development workflow

Start from the current `main`, use a focused branch, and keep solver, verification, API, UI, and cloud-template changes reviewable. Use conventional commits such as `fix(optimizer): reject inconsistent job windows`, `test(scenarios): cover battery reserve boundary`, or `docs(aws): clarify deployment prerequisites`.

## Modeling requirements

- Document time intervals, power/energy units, sign conventions, and scenario assumptions.
- Keep objective weights and carbon-price assumptions visible rather than embedding unexplained constants.
- Preserve production deadlines, critical-load floors, grid limits, battery state-of-charge bounds, and charge/discharge exclusivity.
- Extend the independent post-solve verifier whenever a new decision variable or constraint is added.
- Ensure displayed KPIs and CSV exports are derived from the selected solved schedule, not a separate hand-authored approximation.
- Add deterministic scenario tests for feasible, infeasible, and boundary conditions where practical.

## Data and deployment

Use synthetic scenario data. Do not commit AWS credentials, customer energy data, or private infrastructure state. AWS templates and local tests do not establish a live deployment; describe deployed resources and live verification only when those checks have actually been performed.

## Pull requests

Use the PR template. Include the scenario inputs, solver/runtime version where relevant, exact checks run, independent verification results, and known limitations. Any claimed savings must be labeled as scenario-specific modeled estimates.