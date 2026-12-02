# Twill terms — canonical definitions, language 2.0.0

This is the single definition site for G01–G55. English names are canonical in AI instructions; Russian names are the human-facing equivalents. Kinds describe the conceptual model, not mandatory database tables or APIs. IDs are stable. Interpret composite phrases and record labels through [usage rules](USAGE.en.md).

| ID | Canonical English | Русское имя | Kind | Meaning and boundary |
|---|---|---|---|---|
| G01 | Intent | Замысел | Value | Customer's initial expression of desired change; not yet a complete verifiable specification. |
| G02 | Goal | Цель | Value | Desired state used to judge purpose; not an implementation method. |
| G03 | GoalCondition | Условие применимости | Value | Sourced stated or confirmed assumption on which a Requirement or Goal depends; confirmation status is explicit. |
| G04 | Task | Задача | Entity | Identified Customer assignment with Goal, Scope and a selected sequence of Activities. |
| G05 | Requirement | Требование | Entity | Identified verifiable obligatory property of the Result, grounded in Goal and applicable conditions. |
| G06 | RequirementsBaseline | Базис требований | Value | Accepted immutable revision of requirements together with applicability conditions; used when such a baseline is approved, without assuming a universal named TO-BE stage. |
| G07 | Activity | Деятельность | Entity | Identified cohesive subject work with an open ActivityType, Goal, exactly two Phases and a subject Result. |
| G08 | ActivityType | Вид деятельности | Value | Open subject specialization that supplies result expectations/templates; it does not fix a catalogue size, sequence or separate protocol. |
| G09 | Phase | Фаза | Entity | Identified Preparation or Execution portion of an Activity with its own DoR, DoD and state. |
| G10 | PhaseKind | Вид фазы | Value | Exactly `Preparation` or `Execution`; no third or nested Phase. |
| G11 | Operation | Операция | Entity | An identified permitted step of WorkProtocol, with assigned Role and recorded decision. |
| G12 | WorkProtocol | Универсальный протокол | Policy | Work → Inspection → findings freeze → Remediation → CorrectionReview → Acceptance/Handoff; empty correction work need not be performed. |
| G13 | Contract | Контракт | Value | Versioned agreement on Goal, Scope, DefinitionOfReady, DefinitionOfDone, mandatory rules and VerificationMethods for assigned work. A draft is proposed, not frozen. Once accepted/frozen for Execution its obligations do not change to fit the result. |
| G14 | Scope | Область работы | Value | Authorized obligations/actions and explicit exclusions for the assigned work. |
| G15 | ActivityTemplate | Шаблон деятельности | Value | Supplied criteria, result expectations, skip policy and verification template for a specialization; not an already accepted execution Contract. |
| G16 | SolutionDesign | Предметный проект решения | Value | Subject engineering design for fulfilling requirements; distinct from the service ExecutionPlan for producing that design. No universal activity number is implied. |
| G17 | ReadinessCriterion | Условие готовности | Value | One observable condition required before a particular Phase can begin. |
| G18 | DefinitionOfReady | DoR | Value | Applicable set of readiness conditions. The set's existence does not establish fulfillment. |
| G19 | Admission | Допуск | Event/Decision | Confirmed decision/fact of fulfilled DoR and permission to enter the Phase; not the DoR text. |
| G20 | CompletionCriterion | Критерий завершения | Value | One verifiable mandatory result condition. |
| G21 | DefinitionOfDone | DoD | Value | Agreed completion conditions for a Phase; not an Acceptance event. |
| G22 | ExecutionPlan | План исполнения | Value | Versioned plan for the immediate Execution: necessary WorkSteps, inputs, required Results and checks. Its disposition is explicit: a proposed draft is not accepted; Acceptance belongs to the authorized Reviewer and recording binding. It contains no recursive plan for its own creation. |
| G23 | WorkStep | Рабочий шаг | Value | Identifiable verifiable progress inside a Phase, supported by a result or resolved uncertainty; not a tool call count. |
| G24 | Result | Результат | Entity | Identified artifact, observed external state, or service outcome presented for assessment. A report is the Result when reporting is the Task Goal; a service failure report does not replace a required achieved service state. |
| G25 | ResultRevision | Версия результата | Value | Immutable identity of the submitted result version: e.g. commit, file-manifest digest, or external object ID and version. |
| G26 | Evidence | Свидетельство | Entity | Identified record for a criterion and specific result/input revisions, with method, conditions and actual outcome. |
| G27 | VerificationMethod | Способ проверки | Value | Defined procedure to obtain mechanical, semantic or combined Evidence; not its outcome. |
| G28 | CheckResult | Результат проверки | Value | Outcome of applying a VerificationMethod: confirmed, refuted or undetermined, with grounds and applicability. The outcome concerns the evaluated proposition, not automatically the Acceptance of the Task or report. |
| G29 | Submission | Предъявление | Event/Record | Recorded presentation of a fixed ResultRevision and Evidence for review; not Acceptance. |
| G30 | Inspection | Инспекция | Operation | Primary assessment of the submitted Result against its Contract in an authorized FindingsWindow. |
| G31 | Acceptance | Приёмка | Event/Decision | Positive decision on applicable DoD with no outstanding mandatory Findings. |
| G32 | NonAcceptance | Неприёмка | Event/Decision | Recorded absence of grounds for Acceptance, identifying unmet original conditions; no new right to redesign or retry. |
| G33 | Handoff | Передача | Entity | Identified, versioned transfer of work state or Result through saved/read-back Task materials and an actually sent addressed notification under the selected binding. Sender completion does not prove recipient reading or Acceptance. |
| G34 | SMARFit | Пригодность проекта | Value | Plan assessment for Specific, Measurable, Achievable, Relevant. It contains no mandatory Time-bound condition. |
| G35 | FindingsRegister | Реестр замечаний | Entity | One identified register of mandatory Findings per Activity, shared through Phases, agents and sessions. |
| G36 | Finding | Замечание | Entity | Confirmed violation of an existing obligation; ID, meaning, applicability and closure criteria are immutable after freezing. Not a preference. |
| G37 | FindingsWindow | Окно замечаний | Value/State | Authorized initial formation or the single joint reopening for the Activity. |
| G38 | Freeze | Заморозка | Event/Policy | Decision/fact making the identified obligation/register revision immutable outside its expressly permitted window; a window never permits rewriting old Finding meaning. |
| G39 | OutstandingFindings | Остаток замечаний | Value | Set of mandatory Finding IDs whose closure is not confirmed for the applicable current ResultRevision. |
| G40 | Remediation | Исправление | Operation | Work solely on registered mandatory Findings and justified necessary dependent changes. |
| G41 | RemediationPass | Проход исправления | Entity | One submitted set of corrections plus review of its residual; not a new Activity. |
| G42 | CorrectionReview | Проверка исправлений | Operation | Assessment of original closures and preserved prior corrections; not another primary Inspection. |
| G43 | DeferredProposal | Отложенное предложение | Entity | Separately identified candidate future work/opportunity/risk; neither a current obligation nor permission to execute a new Task. |
| G44 | DeferredBacklog | Реестр отложенных предложений | Entity | Collection of DeferredProposals awaiting Customer disposition. |
| G45 | Customer | Заказчик | Role | Owns Goal, new statements, deferred work and continuation after repeated ScopeDeviation. |
| G46 | Executor | Исполнитель | Role | Assigned Role that produces plans, subject Results, Evidence and corrections inside Contract. |
| G47 | Reviewer | Проверяющий | Role | Assigned Role that assesses compliance/Goal achievement, forms authorized Findings and confirms closures without expanding Goal. |
| G48 | Harness | Harness | Mechanism | Mechanical function of recording and enforcing permitted state/authority under the selected Task binding, not a new semantic decision-maker or a mandatory separate service. Ordinary files/readback and addressed messages implement a valid binding for independent Tasks; an existing managed Task retains its actual owner. |
| G49 | AgentInstance | Экземпляр агента | Value | Technical performer of assigned logical Roles; not a new Role or a source of authority. |
| G50 | Session | Сессия | Value | Context for an AgentInstance's Operations; does not own or reset contracts. |
| G51 | ScopeDeviation | Отклонение от области | Entity | Confirmed out-of-Scope action or attempt; not an ordinary technical correction failure. |
| G52 | CorrectionDirective | Предписание | Entity | First specific Reviewer instruction to stop a proven deviation and return to Contract. |
| G53 | CustomerDecision | Решение заказчика | Entity | Recorded Customer choice of keep or replace after a repeated confirmed ScopeDeviation. This stable term names that specific decision (C20/E21), not every clarification, Goal choice, permission or schedule decision made by the Customer. |
| G54 | Pace | Темп | Value | Observed progress through evidenced WorkSteps relative to time; not message/token volume. |
| G55 | ScheduleExpectation | Ожидаемый срок | Value | Customer-controlled, revisable timing expectation based on Pace; not a hidden DoD condition. |

A *proposed ExecutionPlan* is not an accepted plan. An Activity uses two Phases; a WorkStep is not a Phase. A Subject Skill is an instruction tool, not a Role or a Task. Delivery uses the existing Result, Evidence and Handoff concepts; it adds no compulsory Activity.

`CustomerDecision` is deliberately narrow. Write “clarification by Customer”, “permission from Customer” or “Goal decision by Customer” when that is what actually occurred. Do not record C20/E21 for unrelated permissions.

`CheckResult` has one proposition per assessment. For an external assessment, “the product fails criterion P” can be confirmed while the assessment report meets its own DefinitionOfDone. See [examples](EXAMPLES.en.md) and [authority](AUTHORITY.en.md).
