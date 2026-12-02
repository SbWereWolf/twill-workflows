# Allowed lexical forms and boundary names

The only PhaseKind values are `Preparation` and `Execution`. `Planning` may describe subject work but is never a third Phase. A statement such as “plan accepted” requires actual Acceptance; a file named accepted-plan is not sufficient.

| Form used by instructions/providers | Meaning in Twill | Constraint |
|---|---|---|
| DoR | DefinitionOfReady (G18) | Criteria, not Admission |
| DoD | DefinitionOfDone (G21) | Criteria, not Acceptance |
| Task Goal / TaskGoal | Goal of a Task (G02/G04) | Composite phrase, not an additional entity |
| Activity Goal | Goal of an Activity (G02/G07) | Does not automatically equal final Task Goal |
| Subject Activity Skill | Instruction tool producing an Activity Result | No own authority or lifecycle |
| Task Goal / Composition Skill | Instruction tool selecting and binding Activities to Goal | Not a fourth semantic actor |
| TO-BE / AS-IS / gap | Desired Result / relevant current facts / difference | Required understanding; not a closed list of Activities |
| satisfied / not_satisfied / inconclusive | confirmed / refuted / undetermined **for the same evaluated proposition** | Preserve original provider status in Evidence; no automatic Task verdict |
| pass / fail / unknown | Source check outcome with explicit proposition | Do not equate process exit code with semantic truth |
| unresolved / unknown / not established | undetermined when classifying a CheckResult | Not an authorized no-opportunity conclusion |
| unchanged / no opportunity / skipped | Subject Result disposition allowed by the bound Contract | Not an additional Phase or universal state; still requires supported DoD and delivery |
| blocked / pending / proposed / recorded | Record or decision status with named missing dependency | No new state transition, automatic retry or permission |
| delivery / publication / integration / adoption | Different subject/transfer actions on Result | Delivery always required; the others depend on Goal/Contract |
| CustomerDecision | G53: keep or replace after repeated ScopeDeviation | General consent or factual clarification uses ordinary words, not C20/E21 |
| Independent observation | Evidence independent of the assertion being checked | Does not imply another agent performed it |
| Independent Reviewer | Separate assigned review operation with required actual independence | Same-context self-check must not be claimed as independent |

English is the expression language, not a programming DSL. Ordinary technical words remain allowed. Exact canonical names are required when a record asserts a Twill concept or state; literal code, tool statuses, citations and historical specimens retain their real names. Unknown wording is classified, not silently made into a new Role, Phase or decision.
