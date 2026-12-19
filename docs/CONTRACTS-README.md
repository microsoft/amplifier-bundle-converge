# Contracts index (compatibility repository)

> **Authoritative methodology contracts:**
> The six contracts defining the Converge methodology live in
> **[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**:
>
> - [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md)
> - [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md)
> - [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md)
> - [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md)
> - [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md)
> - [`contracts/feedback-and-learning-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/feedback-and-learning-contract.md)
>
> For authoring and reviewing contracts — including the substitution test and
> 4-way sort — see
> [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md)
> and
> [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md).

## This repository's own bundle and app contracts (`contracts/*.v1.md`)

The contracts under `contracts/` in **this** repository govern this compatibility
bundle and its companion app (rather than serving as the general methodology for
other projects — new external projects should follow `microsoft/amplifier-converge`
above). They remain in force for this repository under its frozen-contract rules
and conformance kits.

### The index

| Contract | What it promises | Status |
| --- | --- | --- |
| [`contracts/composition.v1.md`](../contracts/composition.v1.md) | Converge sits lightly on a host and never touches work that isn't its own. | Locked 2026-09-06 |
| [`contracts/operation.v1.md`](../contracts/operation.v1.md) | A manager session carries work from gap to verified result without spending your attention. | Draft — held loosely 2026-09-06 |
| [`contracts/documents.v1.md`](../contracts/documents.v1.md) | Every vision, contract, proposal, brief, and work item has one readable shape. | Draft — held loosely 2026-09-06 |
| [`contracts/experience.v1.md`](../contracts/experience.v1.md) | Umbrella — behaviors every body of the companion app keeps. | Draft |
| [`contracts/experience-direction.v1.md`](../contracts/experience-direction.v1.md) | Direction — the vision and contracts as one experience. | Locked 2026-09-06 |
| [`contracts/experience-operation.v1.md`](../contracts/experience-operation.v1.md) | Operation — the manager session at work. | Locked 2026-09-06 |
| [`contracts/experience-console.v1.md`](../contracts/experience-console.v1.md) | Manager Console — one pane carrying live conversation beside either place. | Locked 2026-09-06 |
| [`contracts/experience-collaboration.v1.md`](../contracts/experience-collaboration.v1.md) | People collaborate through the shared code host. | Locked 2026-09-06 |
| `contracts/platform-{web,ios,android,macos,windows}.v1.md` | Platform bodies of the companion app, in their own idiom. | Draft (`platform-web` held loosely) |
| [`contracts/surface.v1.md`](../contracts/surface.v1.md) | Earlier two-places contract, carried by the `experience*.v1.md` family. | Superseded 2026-09-03 |

### Anatomy and when a contract locks

Contracts in **this** repository follow the anatomy in
[`contracts/documents.v1.md`](../contracts/documents.v1.md) (50–100 lines, status
only in the H1 parenthetical, line 3 beginning `**Who builds against this:**`,
and the fixed sections `Purpose`, `Core (the teeth)`, `What v1 deliberately does
NOT freeze`, `Conformance kit asserts`, and `Reserved / open questions`). A
contract stays **draft** until all four lock conditions are met (it says what it
means, carries a real example of right and wrong, can be checked against reality,
and the intent steward has read and agreed) and the steward locks it.

### How to propose a change to a locked contract in this repository

Never edit a locked `(FROZEN ...)` contract in place (`.githooks/pre-push` and
`hooks-candidate-guard` refuse direct edits). Propose a change instead by adding
a sibling `<contract>.vN-candidate.md` file with three parts in order:

1. **The exact change**, sentence by sentence.
2. **The evidence** — a cost actually paid or a failure actually caught.
3. **What does *not* change.**

The locked original stays in force until the intent steward ratifies the proposal.

For **new external projects**, follow `microsoft/amplifier-converge`
(`docs/writing-guide.md`, the substitution test, and the 4-way sort) rather than
copying this repository's frozen bundle/app anatomy; see
[`docs/workspace-template/`](workspace-template/README.md) for the workspace
templates shipped with this repository.
