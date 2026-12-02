# Conceptual model and semantic boundaries

Definitions live in [TERMS](TERMS.en.md). This model states their relationships; it does not introduce another vocabulary.

| Relationship | Cardinality / meaning | Consequence |
|---|---|---|
| Customer assigns Task | Task has Goal, Scope and actual assignment | A skill does not authorize itself |
| Task composes Activities | One or more cohesive Results; no universal count | A report-only Task need not run a fictional SDLC |
| Activity has Phase | Exactly Preparation then Execution | Never prepare Preparation recursively |
| Phase has Contract | Applicable Goal, Scope, DoR, DoD, methods and rules | Criteria exist before the work they govern |
| Preparation produces ExecutionPlan | Proposed immediate execution Contract/plan until approved | Drafting is not Admission to Execution |
| Phase contains Operations / WorkSteps | Permitted WorkProtocol operations; subject steps fit inside Work | Tool calls are not Phases or progress by themselves |
| Activity owns FindingsRegister | Exactly one shared register across both Phases | Actor changes and native nodes create no extra windows |
| Finding refers to original obligation | Frozen ID, meaning, applicability, closure criterion | Cannot enlarge a small defect under the same ID |
| Evidence supports a proposition | ResultRevision, inputs, method, conditions, observed outcome | Hash identity is not semantic proof or retrieval |
| CheckResult classifies a proposition | confirmed / refuted / undetermined | A refuted external product can yield a valid report |
| Submission identifies ResultRevision | Fixed presented subject and Evidence | Submission is not Acceptance |
| Acceptance judges a Phase Result | All original DoD confirmations and empty residual | No optional polishing after sufficient confirmation |
| Handoff transfers operation state/result | Saved/read-back record plus addressed notification | Sent is not read; either can be independent of Acceptance |
| Task completion includes delivery | Goal fulfilled and required target/notification Evidence | Phase acceptance or private workspace is insufficient |
| AgentInstance occupies Role in Session | Actual assignment governs permissions | Role name does not establish independent review |
| Harness records mechanical facts | Existing task binding; no new service required | Recording another actor's real decision does not author it |

## Ownership is not storage

The Customer owns the requested Goal and scope changes. The Reviewer owns the actual semantic evaluation under its assigned operation. The Executor owns creation/correction of the subject Result. Harness is the mechanical recording/checking function, not another expert or product owner. A file write may be performed by an assigned actor as clerical work; it cannot invent another role's decision.

## Identity is not authority or freshness

A stable ID names an object. A revision identifies its bytes/state. An assignment gives authority. Evidence supports a proposition under stated conditions. No one of these substitutes for the others. The historical snapshot must remain obtainable, not merely named by an old hash at a changed path.

## Reuse without fictional work

A previously verified Task result may supply an input if its identity and applicability are checked. The current DoR still applies. Do not create historical Activity instances that did not occur. Understanding TO-BE, AS-IS and their gap is always required, but existing verified information need not be re-derived.

For research, the gap may be missing knowledge. Validate premises independently without writing new probe code; the unknown answer remains the assigned Result, not an impossible prerequisite. Subject work such as creating tests remains allowed only in the Activity authorized to produce them.

## Skill and profile boundaries

Public goal skills compose work and explicitly bind contextual method assumptions before Contract freeze. Subject skills provide methods. `twill-activity` provides operation instructions. None replaces this language. A historical no-code documentation shortcut belongs to the code-change profile, not to a Task whose Goal is the document itself. Partial subject methods must identify their actual partial Result; they may not claim unperformed later work.

A service Result can be external state; its delivery includes a report. A correct negative research report may complete a research Goal. A report that the requested recovery failed cannot complete a Goal requiring recovered service.
