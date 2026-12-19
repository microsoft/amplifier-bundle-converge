# Converge manager overview

When using **Converge**, agree on the outcome and essential promises first, then
derive work from the current gap between those promises and reality. Direction
changes are settled explicitly before dependent implementation follows them.

## Authoritative methodology

The single authoritative source is
**[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**:

- Vision: `docs/VISION.md`
- Six methodology contracts:
  `contracts/shared-direction-contract.md`,
  `contracts/system-design-and-decomposition-contract.md`,
  `contracts/ownership-and-collaboration-contract.md`,
  `contracts/execution-and-recovery-contract.md`,
  `contracts/verification-and-delivery-contract.md`,
  `contracts/feedback-and-learning-contract.md`
- Writing & modularity guidance: `docs/writing-guide.md` (substitution test and
  4-way sort for replaceable boundaries; preserving deliberate specificity where
  warranted)
- Practical guides: `guides/people-guide.md`, `guides/agent-guide.md`,
  `guides/reviewer-guide.md`

Where this compatibility bundle's older notes disagree with
`microsoft/amplifier-converge`, **`microsoft/amplifier-converge` wins**.

## Roles and attention

- **Intent steward / outcome owners** — set direction, priorities, constraints, and
  taste, and make decisions reserved for people (ratifying direction changes,
  irreversible or destructive choices, checks only a person or device can perform,
  and priority or stop).
- **Manager session** — coordinates planning, bounded parallel work, independent
  verification, integration within authority, and concise return briefs.
- **Worker sessions** — carry bounded outcomes in isolated working copies and return
  with inspectable evidence, honest blockers, or decision needs.

## Direction and contracts

Follow `microsoft/amplifier-converge/contracts/shared-direction-contract.md` and
`docs/writing-guide.md`:

- Judge vision and contracts by **meaning, checkability, and right altitude**, not
  by retired Protocol v3 templates (`DRAFT`/`FROZEN` stamps, Freeze Bar,
  `IDIOM`/`NOT-ASSERTABLE` jargon, or rigid 5-section layouts).
- Keep proposals clearly distinguishable from accepted agreements using the target
  repository's own review workflow. Keep commit SHAs, `file:line` citations, and
  measurements in PR descriptions or linked evidence records rather than inline in
  contract prose.
- Only if a target repository explicitly stamps files `(FROZEN ...)` or `RATIFIED`
  with a candidate-file guard do edits go through a sibling
  `<contract>.vN-candidate.md` proposal; respect any guard refusal and never bypass
  it.

## Routing compatibility entry points

- **Methodology or contract review** → `converge:protocol-authority`
- **Framing options and owner decisions** → `converge:negotiator`
- **Drafting reviewable direction or contract changes** → `converge:proposal-drafter`
- **Verifying repo reality against agreed promises** → `converge:reconciler`
- **Procedural skills** (contributed while `/mode converge-manager` is active):
  `converge-methodology`, `seam-test`, `proposing-a-change`, `lane-brief`.

## Legacy app and recipe notes

If you run this repository's legacy companion app (`scripts/run-app.sh`,
`app/README.md`), manager sessions register via
`uv run scripts/register-manager.py --steward <name>`. The legacy
`recipes/seed-reconcile.yaml` recipe uses `schema_version: 2` and declares its own
dependency closure for repositories that still maintain `ledger/rows.yaml`.
