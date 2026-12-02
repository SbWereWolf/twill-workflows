# Twill Language 2.0.0 — canonical Ubiquitous Language

Twill is the domain language for accountable work by Customer, Executor and Reviewer using a mechanical Harness function. It is expressed in English, with canonical Russian names for human use. It is **not** a programming DSL, a skill discovery engine, a fixed SDLC catalogue or a new orchestration service.

This directory is the single normative language source in Twill Workflows 3.0.0. The manifest identifies its edition and exact files; each of the 43 skill entry points pins it. Definitions are not owned by `twill-activity`: that skill is an operational consumer of this language.

## Read and apply

1. Validate the assigned skill's language binding using [the manifest](LANGUAGE-MANIFEST.json). A mismatch is a visible version conflict, not permission to silently fall back to a different definition.
2. Read [the conceptual model](MODEL.en.md), [canonical terms](TERMS.en.md), [invariants](INVARIANTS.en.md) and [usage rules](USAGE.en.md). On resume, reuse the identified applicable language edition; do not reload historical conversations.
3. Resolve actual Role authority with [AUTHORITY](AUTHORITY.en.md), state boundaries with [LIFECYCLE](LIFECYCLE.en.md), and commands versus facts with [commands](COMMANDS-EVENTS.en.md) and [events](EVENTS.en.md).
4. Apply [recording](RECORDING.en.md) and [record semantics](RECORDS.en.md). Files/readback and addressed messages are valid for independent Tasks. A managed Task keeps its selected owner's real mechanism.
5. Public Task Goals apply the existing policies: [factual basis](policies/UNDERSTANDING.en.md), [composition](policies/COMPOSITION.en.md), [closed decisions/preservation](policies/DECISION-POLICY.en.md), and [delivery](policies/DELIVERY.en.md). Internal subject algorithms are tools, not competing authority.
6. Use [the decision index](decisions/INDEX.en.md) to load the applicable closed outcome/action table, not the full evaluation library. [Vocabulary](VOCABULARY.en.md) maps technical labels without inventing states.
7. Record the Observation/Evidence, assessment against the original obligation, closed outcome, actual authorized decision and action. A pending decision identifies its owner and blocks only dependent work. It does not count as Acceptance.

**Do not silently repair a contradiction:** establish its exact source and affected obligation; apply [precedence](SOURCE-PRECEDENCE.en.md). Do not reinterpret a frozen Contract, create an extra FindingsWindow, auto-replace an Executor or make a new equivalent Task to continue denied work.

## Edition and implementation boundaries

The 55 G, 29 R, 26 C and 27 E identifiers remain stable. This release restores source ownership, explicit relationships, state/record distinctions and the later adopted policies. It does not add a Role, Phase or Activity. A one-Activity Task is valid.

Examples are instructional fixtures, not evidence that they happened. Machine checks detect declared invariants, missing/mismatched references and curated contradictions. They cannot prove an arbitrary agent's reasoning correct, provide actual Customer consent, guarantee private-context independence or enforce a physical time limit.

No backward compatibility is provided. Former policy, definition and registry paths are absent. Every consumer must reference this edition directly; there are no forwarding pages, data mirrors, symlinks, compatibility aliases or runtime fallbacks. Historical specimens describe past facts only.
