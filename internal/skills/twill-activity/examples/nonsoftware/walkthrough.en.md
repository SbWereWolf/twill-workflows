# Worked subject example outside SDLC

This is a **manual same-session illustration**, not an independent agent evaluation. The assignment/admission IDs are synthetic test givens and must not be used as actual authorization. The skill must also work with a selected process containing only this Activity.

## Preparation

Read [preparation-input.json](preparation-input.json) and [input-catalogue.csv](input-catalogue.csv). The subject is a category count, not software construction. The concrete [proposed-plan.json](proposed-plan.json) supplies Execution DoR/DoD, WorkSteps, verification and SMARFit. It remains proposed; no Reviewer Acceptance or host freeze is claimed.

Preparation ends at its proposed Submission/Handoff. It does not execute the count or manufacture the next role's decision. There is no nested preparation of this preparation and no ten-stage catalogue.

## Execution as a separate controlled fixture

[execution-input.json](execution-input.json) supplies a synthetic already-accepted execution contract and assignment. It is a separate test state, **not an assertion that the previous proposed plan was actually accepted**.

The subject work was manually authored and executed through a deterministic script in this authoring session. It creates the actual `summary.csv`, checks its counts and preserves the input. The output and Evidence are in the manual verification directory (historical standalone example; not evidence of an independent run in this release). The resulting Handoff is proposed because this environment has no Twill registration capability. The output is not an accepted Activity Result.

Reproduce the mechanical subject work using `python scripts/replay_subject_smoke.py --output-dir <new-directory>` from the skill root. This command does not call an LLM, perform a semantic Review, or advance workflow state.

## What an actual skill evaluation must do

Supply only the skill, one assignment and the input data to a fresh assigned actor. Keep evaluator expected counts and rubrics outside its context. W01 evaluates planning behavior; W02 evaluates actual subject work. Record the agent's output and tool actions separately. A ready-made working example is instruction material, not evidence that an agent followed it in a fresh session.
