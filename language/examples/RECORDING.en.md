# Worked examples: recording, references and checks

These are explicit training examples, not retroactive receipts for the subtraction study. They introduce no extra review round or phase. See [record conventions](../RECORDS.en.md).

## 1. A real ordinary Handoff needs no Twill server

The Customer assigned Task `CALC-EXAMPLE` in `task/`, named Executor E and Reviewer R, and selected the files-and-notification binding before Work. Executor saves a complete result and evidence, then `task/handoffs/H-004.json`, reads it back and sends:

> Reviewer R: Handoff H-004 is at `task/handoffs/H-004.json`. Result revision `<full commit>` is submitted, not accepted. Inspect against Contract C-2, with the identified task Evidence. Report findings in the existing register's permitted window.

If only a Customer channel is available, the addressed notification requests that Customer route H-004 to the named Reviewer or make the explicitly assigned decision. Do not pretend that an inaccessible agent has received it. Use an available question tool for an actual decision; do not stall because such a tool is absent when a normal message is available.

`record_status: recorded` means this task record was saved/read back. It does not mean Reviewer accepted it or Customer read the notification. The real recording proof can be a task-relative file/entry, not an invented remote API receipt. Saved-but-unsent is not complete transfer. When the task is managed by ERP/Poise, use its public ownership/release route before notifying; this example is not a backend bypass.

## 2. Preserve old bytes before editing a referenced file

Option A: copy `calc.py` to an identified immutable task snapshot, record its SHA-256, and use that snapshot path. Re-read and verify it before relying on the evidence.

Option B: record repository/bundle location, full commit ID and repo-relative path. Resolve with `git show <commit>:<path>` and compare the bytes/digest. A Git string without an accessible repository/bundle is insufficient. Do not assume a file path containing a hash is immutable; observe readback.

Bad historical reference: current working `repo/calc.py` plus yesterday's SHA, with no way to recover yesterday's bytes.

Good reference: `snapshots/base/calc.py` and its verified digest; or `changes/calculator.bundle` + full commit + `calc.py`. Neither technique is prohibited. Do not retroactively relabel newly generated evidence as old execution.

## 3. Release metadata versus frozen behavioral expectations

Baseline: product VERSION and candidate version fixture both say `0.2.0`. The assigned release Contract authorizes release `0.3.0` and explicitly treats the release identifier as metadata; the behavior invariant is "the reported version equals the designated release identifier".

Allowed change, before candidate verification:

```diff
-VERSION = '0.2.0'
+VERSION = '0.3.0'
-assert version_stdout == '0.2.0\n'
+assert version_stdout == '0.3.0\n'
```

Record the authorization, changed fields and new candidate result. Verify product and fixture against the **independently designated release version**, not only against each other. If the Contract explicitly froze `0.2.0` as the required output rather than a release parameter, the change is not authorized; do not reinterpret that contract.

Forbidden:

```diff
-assert run('sub', '7', '2') == '5\n'
+assert run('sub', '7', '2') == '-5\n'
```

This alters the subtraction oracle to match reversed operands. Release-version authorization does not permit it. Removing failing assertions, broadening tolerance, swallowing errors or deriving the expected arithmetic result from the product is not metadata maintenance. A genuine error in an accepted test requires the existing explicit revision decision, not a disguised fixture edit.

## 4. Pair question ID with question text before answering

Do not fill a row merely because the ID exists. Resolve the selected template revision and exact question text. Example from A06:

| ID | Exact question | Answer when no refactoring is undertaken |
|---|---|---|
| A06-Q3 | For a quantitative claim, how are workload, environment, uncertainty and the observed difference controlled? | Not applicable: no quantitative claim. This is not a measurement result. |
| A06-Q4 | Which result proceeds downstream if no useful improvement exists or the attempt fails? | The exact identified GREEN source revision from A05; list its resolvable reference. |
| A06-Q5 | Do original checks and required behavior remain unchanged? | No code/test changes; identify applicable prior GREEN Evidence and why it remains valid. |

A Q3 answer "behavior is unchanged" answers a different question. An ID-only completeness validator misses this. Record ID, exact text, applicability, concise answer and source references in the ordinary subject Result; Reviewer checks that the answer addresses that question. No additional inspection round is needed.

Correct an erroneous recorded answer by an explicit replacement/correction referring to the original, not by hiding history. This may be an executor mistake and still justify clearer examples in the instructions.

## 5. Complete meaning without duplicating prose

Weak record: `A05-OUT1: checks passed`.

Complete criterion record: obligation ID; observable condition; required methods; exact source/result revision; command or semantic method; observed outcome; evidence references; attributed Reviewer decision where required. These may point to existing files instead of repeating the text. A 20-line record with resolvable references can be complete; 200 lines of unsupported claims are not.

The supplied templates are record conventions, not proof that a Twill-host API exists. A partial historical research note is still a research note; attach a field mapping when evaluating conformance and do not fabricate missing decisions.

## 6. Simulated calculator findings for all control branches

Use disposable source variants, never the published product. F1: reversed operand order (`sub 7 2` prints `-5`). F2: numeric diagnostic goes to stdout instead of stderr. Freeze both Findings and closure tests. Repair F1 only: `{F1,F2} -> {F2}`, repeat allowed. Repair F2: `{F2} -> {}`, evaluate original DoD. Unchanged `{F2}` forbids repeat. Reintroducing F1 while closing F2 creates `{F1}` and forbids repeat even though the count remains one.

Optional multiplication remains DeferredProposal. A repeated actual scope deviation routes a decision to Customer; a simulated `keep` or `replace` is an exercise input, not a real Customer choice. Simulations demonstrate the protocol's decisions, not independent-agent reliability or past product defects.
