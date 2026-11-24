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

Status: the unit tests run in this repository. The behavioral tasks are specified but have not been run against an agent.
