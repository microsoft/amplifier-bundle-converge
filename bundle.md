---
bundle:
  name: converge
  version: 0.2.0
  description: >
    Thin compatibility wrapper around the authoritative Converge methodology
    (https://github.com/microsoft/amplifier-converge) and Amplifier's built-in
    capabilities. Provides backward-compatible agent, mode, skill, and optional
    legacy guard entry points aligned with microsoft/amplifier-converge (docs/VISION.md,
    the six methodology contracts, docs/writing-guide.md, and guides/). Assembles on
    the lean anchors base.

includes:
  - bundle: git+https://github.com/microsoft/amplifier-foundation@main#subdirectory=bundles/anchors/bundle.md
  - bundle: git+https://github.com/microsoft/amplifier-work-tracker@main#subdirectory=behaviors/work-tracker.yaml
  - bundle: converge:behaviors/converge

# NO top-level `spawn:` block — deliberately. A composed bundle's
# `spawn.exclude_tools` would strip tools from every spawned sub-agent in every
# session it composes into, including unrelated work. Do NOT add one here.
---

# Converge (Compatibility Bundle)

> **Authoritative methodology:**
> **[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**
> is the single source of truth for the Converge methodology. New Amplifier setups
> do not need this bundle — use `microsoft/amplifier-converge` together with
> Amplifier's built-in capabilities directly.

This bundle remains available as a **thin compatibility wrapper** for existing
installations and pinned integrations. Divergent Protocol v3 ceremony
(`DRAFT`/`FROZEN` heading stamps, Freeze Bar, `IDIOM`/`NOT-ASSERTABLE` matrices,
rigid 5-section contract templates, and inline `file:line`/SHA evidence dumps in
contracts) has been removed from the active agents, skills, awareness context,
and mode.

## Authoritative references (`microsoft/amplifier-converge`)

- Vision: [`docs/VISION.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/VISION.md)
- Contracts:
  - [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md)
  - [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md)
  - [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md)
  - [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md)
  - [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md)
  - [`contracts/feedback-and-learning-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/feedback-and-learning-contract.md)
- Writing & modularity guidance: [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md) (including the substitution test and 4-way sort)
- Practical guides:
  - [`guides/people-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/people-guide.md)
  - [`guides/agent-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/agent-guide.md)
  - [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md)

## Compatibility entry points provided by `behaviors/converge.yaml`

- **`converge:protocol-authority`** — methodology and contract review grounded in
  `microsoft/amplifier-converge` (`guides/reviewer-guide.md` and `docs/writing-guide.md`).
- **`converge:negotiator`** — frames options, trade-offs, recommendations, and owner
  decisions under Shared Direction and Ownership & Collaboration.
- **`converge:proposal-drafter`** — drafts reviewable vision or contract changes
  following `docs/writing-guide.md` and the target repository's conventions.
- **`converge:reconciler`** — verifies repository reality against agreed promises
  under Verification & Delivery.
- **`converge-manager` mode & methodology skills** — opt-in manager mode contributing
  `converge-methodology`, `seam-test`, `proposing-a-change`, and `lane-brief`.
- **`hooks-candidate-guard`** — legacy compatibility hook; activates only on files
  explicitly carrying `(FROZEN ...)` or `RATIFIED` markers (`require_frozen_marker: true`).

Historical Protocol v3 files (`docs/PROTOCOL.md`, `docs/LEDGER-FORMAT.md`,
`docs/VISION.md`, and `contracts/*.v1.md`) remain in this repository strictly as
archived history for legacy tooling and tests, not as active methodology.
