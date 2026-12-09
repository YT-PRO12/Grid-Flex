## Change summary
<!-- Describe the planning, optimization, UI, API, or deployment behavior changed. -->

## Model and operational boundaries
- [ ] Scenario inputs and units are explicit and reproducible.
- [ ] Solver constraints and objective trade-offs are documented.
- [ ] The independent post-solve verifier covers affected invariants.
- [ ] Results are labeled as modeled synthetic estimates, not guaranteed savings.
- [ ] No change implies control of physical equipment or live SCADA.
- [ ] AWS deployment claims are backed by actual deployed-resource verification.

## Verification
```text
<!-- Include exact tests, scenario names, solver output, and environment. -->
```
- [ ] Relevant scenario and constraint tests pass.
- [ ] Exported schedules match the selected solved plan.
- [ ] Failure and infeasible-scenario behavior is checked.

## Reviewer notes
<!-- Include changed constraints, trade-offs, and remaining cloud checks. -->