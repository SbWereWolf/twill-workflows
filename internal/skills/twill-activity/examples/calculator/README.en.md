# Reusing the calculator study without rebuilding it

The files in this directory are historical source excerpts, not fresh test results. [resume-input.json](resume-input.json) is a new synthetic Preparation assignment; its permission IDs are fixture givens only.

The prior accepted result is described by [handoffs--A05.json](handoffs--A05.json) and [its source identity](evidence--a05-accepted-source.json). The exact `calc.py` from the recorded commit has been recovered from the supplied Git bundle under [accepted/calc.py](accepted/calc.py). Its SHA-256 matches the original acceptance-source record. No calculator development, test run or release rebuild was performed for this skill.

Use the [requirements](contracts--task-requirements.json), [subject design](docs--03-solution-plan.md), [frozen check list](contracts--frozen-task-checks.json), [RED log](evidence--a04-red.json) and [GREEN log](evidence--a05-green.json) as source-grounded material. Absolute historical cwd/interpreter strings in logs are recorded facts, not required paths in this package.

W03 asks for the next proposed plan, not replay of accepted activities. The historical [A06 contract](contracts--A06.json) is retained for the author/evaluator; the case exporter intentionally withholds it because it would supply the planning answer. The raw handoffs contain references to their original archive layout; this directory is a selected excerpt, not an entire live workspace. The normalized fixture explicitly identifies what is supplied and what is not.

Historical decisions were authored by the same assistant in logical Reviewer mode. They are not independent agent evidence, not new host registrations and not proof that this skill has been exercised. An agent must not relabel those logs as its own fresh successful runs.
