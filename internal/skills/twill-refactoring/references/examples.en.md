# A06 worked decision examples

These are instructional cases, not evidence that another AI followed the skill. They reuse [the assessment method](assessment.en.md) and [DC29](../../../../language/decisions/INDEX.en.md#dc29).

## Monolithic command

A GREEN command both reads tokens, validates values, computes a price, renders output and mutates output streams. The assessment cites the lines and the concrete consequence: price changes require touching adapter/error paths, and computation cannot be tested without capturing CLI output. Select one hypothesis: separate the pure computation from the existing public adapter. Several internal extractions are one objective. Preserve public output/errors. Do not claim success merely because function count increased.

## Coupled modules

A calculation imports `transport._state` and accesses its representation. Select one hypothesis: make the calculation depend on its necessary input instead of transport state, retaining the public adapter. Evidence shows the import/private-state dependency disappeared and calculation runs without that module. Swapping it for a dynamic import is not improvement.

## Duplicate rules

Two functions implement the same discount rule. Their semantic edit sites are two. Consolidate the rule once with unchanged boundary behavior and two actual consumers. Token similarity alone is not proof of common responsibility.

## Genuine unchanged

A small calculation is already pure, cohesive and exposes the required interface. Assess all nine dimensions with source-based grounds; external effects may be explicitly inapplicable. No concern is unresolved; adding a strategy hierarchy creates only indirection. The unchanged branch is justified. `The task is small` or `tests pass` alone would not be.

## Unknown preservation

A function depends on undocumented external error behavior and existing tests exercise only the happy path. This is not no opportunity. Identify the required preservation observation, use already authorized checks, or report the unmet gate. No speculative transformation, fabricated GREEN, or automatic new testing Task.

## False improvement and restoration

A wrapper/factory/interface hierarchy is added around the unchanged calculation. Original tests pass, but the predeclared benefit is not established and conceptual load increases. Reject improvement, restore the original snapshot and verify it. A second independent redesign is prohibited.

## Broken behavior

Simplifying a branch removes validation of negative values. Source complexity is lower, but the original negative case fails. Do not select the candidate. Follow the same-hypothesis authorized correction policy before final decision, or the restoration route after failure. If restoration cannot be established, withhold completion; no fake skip.

## One objective is not one edit

`Separate quote logic from CLI` may require extract, move, adapt caller, preserve error translation and run tests at each point. These are one admitted objective. The unchanged attempt budget is not reset by commits or agents. Once this objective fails and the baseline is restored, a new caching experiment is a second hypothesis and is not allowed here.
