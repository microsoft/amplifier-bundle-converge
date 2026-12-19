# Amplifier Converge (Compatibility Bundle)

> **Authoritative methodology:**
> **[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**
> (also introduced at <https://microsoft.github.io/amplifier-converge/>) is the
> single authoritative source for the Converge methodology.
>
> **New setups do not need this bundle.** Use `microsoft/amplifier-converge`
> together with Amplifier's built-in capabilities directly. This repository
> remains available as a **thin compatibility wrapper** for existing bundle users
> and pinned integrations.

## The authoritative methodology (`microsoft/amplifier-converge`)

Converge is a tool-agnostic way for people and agents to lead larger bodies of
work together: sharing direction, dividing responsibilities, keeping connections
dependable, executing authorized work, verifying real outcomes, and learning from
feedback.

Read the methodology directly from **`microsoft/amplifier-converge`**:

- **Overview & videos:** [`README.md`](https://github.com/microsoft/amplifier-converge/blob/main/README.md) · <https://microsoft.github.io/amplifier-converge/>
- **Vision:** [`docs/VISION.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/VISION.md)
- **Six methodology contracts:**
  - [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md) — agree on the outcome and change it deliberately
  - [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md) — build focused parts with dependable connections
  - [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md) — assign outcomes and authority, then coordinate where responsibilities meet
  - [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md) — carry work through without losing or duplicating it
  - [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md) — demonstrate a usable result
  - [`contracts/feedback-and-learning-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/feedback-and-learning-contract.md) — turn observations into lasting improvements
- **Writing & modularity guidance:** [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md) — right altitude, the **substitution test** for replaceable boundaries, and the **4-way sort** (commitments, labeled examples, locators in inventories/maps, evidence in PRs/linked records)
- **Practical guides:**
  - [`guides/people-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/people-guide.md)
  - [`guides/agent-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/agent-guide.md)
  - [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md)

## What changed in this bundle

Older revisions of this bundle carried a heavier Protocol v3 convention
(`docs/PROTOCOL.md`, `docs/LEDGER-FORMAT.md`) that diverged from
`microsoft/amplifier-converge`. That divergent ceremony — `DRAFT`/`FROZEN`
heading stamps, the 4-condition `Freeze Bar`, `IDIOM`/`NOT-ASSERTABLE` jargon,
rigid 5-section contract templates, mandatory `<contract>.vN-candidate.md`
sibling files, and inline `file:line`/SHA evidence dumps inside contracts — has
been **removed from the active bundle surface**:

- `context/converge-awareness.md` and `context/methodology-reference.md` point
  directly to `microsoft/amplifier-converge`.
- All four compatibility agents (`protocol-authority`, `negotiator`,
  `proposal-drafter`, `reconciler`) reference `microsoft/amplifier-converge`
  rather than `@converge:docs/PROTOCOL.md` or `@converge:docs/LEDGER-FORMAT.md`.
- The retired `freeze-bar` and `ledger-disposition` skills have been removed and
  replaced by `converge-methodology` alongside methodology-aligned `seam-test`,
  `proposing-a-change`, and `lane-brief` skills (contributed only while
  `/mode converge-manager` is active).
- `docs/workspace-template/{VISION,CONTRACT,AGENTS-addendum}.md.template` align
  with `microsoft/amplifier-converge/docs/writing-guide.md`.

## Compatibility surface (for existing bundle users)

Existing users who still compose this bundle keep working without broken bundle,
behavior, agent, or mode names:

- **Composable behavior (`--app`):**
  ```
  amplifier bundle add git+https://github.com/microsoft/amplifier-bundle-converge@main#subdirectory=behaviors/converge.yaml --app
  ```
  Provides the compact orientation (`context/converge-awareness.md`), the four
  methodology-aligned compatibility agents, the opt-in `converge-manager` mode
  and its skills, the `amplifier-work-tracker` behavior include, and the legacy
  `hooks-candidate-guard` hook (which activates only on files explicitly carrying
  `(FROZEN ...)` or `RATIFIED` markers, leaving standard
  `microsoft/amplifier-converge` contracts untouched).
- **Root bundle (`bundle.md`):** composes `anchors`, `amplifier-work-tracker`,
  and `behaviors/converge.yaml`.
- **Collaborative instructions package (`packages/collaborative/`,
  `behaviors/collaborative.yaml`, `bundles/collaborative/`):** preserved intact
  for pinned collaborative consumers.
- **Optional supervisor-entry hook (`behaviors/supervisor-entry.yaml`,
  `modules/hooks-supervisor-entry/`):** preserved intact for opt-in consumers.
- **Legacy companion app & library (`app/`, `src/amplifier_converge/`,
  `recipes/seed-reconcile.yaml`):** preserved for legacy compatibility; see
  [`app/README.md`](app/README.md) and
  [`src/amplifier_converge/README.md`](src/amplifier_converge/README.md).

## Archived Protocol v3 history

The following files remain in this repository **only** as archived historical
records for legacy tooling, conformance fixtures, and `hooks-candidate-guard`
regression tests — **not** as live methodology:

- `docs/PROTOCOL.md` and `docs/LEDGER-FORMAT.md`
- `docs/VISION.md` and `contracts/*.v1.md`
- `ledger/`, `conformance/`, `docs/design/`, and `docs/workflow/`

## Getting started without this bundle

See [`docs/ADOPTING.md`](docs/ADOPTING.md) for a quick guide to using
`microsoft/amplifier-converge` directly with Amplifier's built-in capabilities
(or continuing with this compatibility bundle if an existing project depends on it).

## Contributing

> [!NOTE]
> This project is not currently accepting external contributions, but we're actively working toward opening this up. We value community input and look forward to collaborating in the future. For now, feel free to fork and experiment!

Most contributions require you to agree to a
Contributor License Agreement (CLA) declaring that you have the right to, and actually do, grant us
the rights to use your contribution. For details, visit [Contributor License Agreements](https://cla.opensource.microsoft.com).

When you submit a pull request, a CLA bot will automatically determine whether you need to provide
a CLA and decorate the PR appropriately (e.g., status check, comment). Simply follow the instructions
provided by the bot. You will only need to do this once across all repos using our CLA.

This project has adopted the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
For more information see the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) or
contact [opencode@microsoft.com](mailto:opencode@microsoft.com) with any additional questions or comments.

## Trademarks

This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft
trademarks or logos is subject to and must follow
[Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship.
Any use of third-party trademarks or logos are subject to those third-party's policies.
