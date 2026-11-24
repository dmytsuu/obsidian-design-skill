# Evaluations

[tasks.json](tasks.json) holds behavioral tasks for the skill, one or more per operation, and trigger phrases that should and should not activate it.

Run a task by giving its `prompt` to an agent with the skill installed, then:

1. Run each command in `checks` against the agent's output. Each must exit 0.
2. Grade each item in `criteria` as pass or fail, quoting the evidence.
3. Record the agent, model, date, and results.

The deterministic tooling has its own unit tests:

```sh
cd <skill>
python -m unittest discover -s tests
```

## Synthetic regression scenarios

[regression/scenarios.json](regression/scenarios.json) holds product-neutral scenarios (telemetry, analytics, media, reading, scheduling, banking, public forms, wearables, kiosks, and more) across every capability profile. Each resolves a profile with a product shorthand, checks every resolver invariant, and then checks its own assertions:

```sh
python <skill>/scripts/obsidian.py scenarios
```

They guard against classes of failure, not one application: flat controls on capable targets, presets used as resource limits, live sampling or tracked light without verified capability, degradation out of order, and identity that changes with the implementation stack. Add a scenario whenever a new class of failure is found.

Status: the unit tests and the regression scenarios run in this repository. The behavioral tasks are specified but have not been run against an agent.
