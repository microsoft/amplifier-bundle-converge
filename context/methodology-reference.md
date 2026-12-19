# Converge methodology reference

The single authoritative source for the Converge methodology is
**[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**
(also introduced at <https://microsoft.github.io/amplifier-converge/>).

This bundle (`microsoft/amplifier-bundle-converge`) is a **thin compatibility wrapper**
around that methodology and Amplifier's built-in capabilities. When this bundle's
older files disagree with `microsoft/amplifier-converge`, **`microsoft/amplifier-converge` wins**.

## Authoritative documents (`microsoft/amplifier-converge`)

Read the relevant source directly from `microsoft/amplifier-converge` (a local checkout
when present, or from GitHub `main`):

- **Overview:** [`README.md`](https://github.com/microsoft/amplifier-converge/blob/main/README.md)
- **Vision:** [`docs/VISION.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/VISION.md)
- **Writing & modularity guidance:** [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md)
- **Six methodology contracts:**
  - [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md) — agree on the outcome and change it deliberately
  - [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md) — build focused parts with dependable connections
  - [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md) — assign outcomes and authority, then coordinate where responsibilities meet
  - [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md) — carry work through without losing or duplicating it
  - [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md) — demonstrate a usable result
  - [`contracts/feedback-and-learning-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/feedback-and-learning-contract.md) — turn observations into lasting improvements
- **Practical guides:**
  - [`guides/people-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/people-guide.md) — leading areas, dividing responsibilities, adapting together
  - [`guides/agent-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/agent-guide.md) — orienting, checking clarity, executing, verifying, and recovering
  - [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md) — reviewing vision and contracts by meaning, not templates

## Key boundaries to preserve

- **Judge by meaning, not templates.** The methodology leaves file names, approval
  tools, storage, and visual formats open. Do not grade or rewrite documents against
  matching headings, file counts, or a fixed section template (`guides/reviewer-guide.md`).
- **Right altitude — substitution test and 4-way sort (`docs/writing-guide.md`).**
  When an agreement defines a replaceable boundary, ask: *could another conforming
  implementation satisfy every promised outcome without editing the vision or contract?*
  If so, state the role, public interaction, observable guarantees, and failure behavior
  rather than naming a specific implementation. Sort named details by purpose:
  1. **Commitments** (standards, security boundaries, compatibility targets, or
     deliberate product bets, with scope and reason) — keep in the contract.
  2. **Examples** — keep only when explicitly labeled as examples.
  3. **Locators** (which repo or component fills a replaceable role today) — move to an
     inventory or map (such as `family.toml` or `components/README.md`).
  4. **Evidence** (commit SHAs, `file:line` citations, measurements, PR receipts) — keep
     in PR descriptions, proposals, or linked non-normative evidence records rather than
     inline inside contract prose.
  Single-product, compatibility, or platform-specific agreements need not invent
  interchangeable abstractions (`guides/reviewer-guide.md`, *Replacing or adding an
  implementation*).
- **Authority stays explicit.** Applying Converge never grants new objectives, spending,
  publication, or changes to another owner's commitments. Within agreed scope and limits,
  reversible choices proceed without extra approval stops.

## Retired Protocol v3 ceremony (do not impose)

Older revisions of this bundle carried a heavier Protocol v3 convention (`docs/PROTOCOL.md`,
`docs/LEDGER-FORMAT.md`). Those files remain in this repository **only** as archived
history for legacy tooling and tests. Do **not** impose any of the following on a
repository unless that repository explicitly adopts them:

- `DRAFT` / `FROZEN` / `RATIFIED` heading stamps or the 4-condition `Freeze Bar`
- `IDIOM` / `NOT-ASSERTABLE` conformance matrix jargon
- Rigid 5-section contract templates or line-count quotas
- Mandatory `<contract>.vN-candidate.md` sibling proposal files (only required when a
  target repo itself enforces a locked-file guard)
- `ledger/rows.yaml` YAML schemas or inline `file:line` / commit-SHA evidence dumps inside
  contract bodies
