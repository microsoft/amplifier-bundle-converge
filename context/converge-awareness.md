# Converge

This bundle is a thin compatibility wrapper around the authoritative Converge
methodology at `https://github.com/microsoft/amplifier-converge` and Amplifier's
built-in capabilities. New setups do not need this bundle; read the methodology
repo directly (`docs/VISION.md`, the six `contracts/*.md`, `docs/writing-guide.md`,
and `guides/{people,agent,reviewer}-guide.md`).

Merely including this bundle does not make unrelated work a Converge operation.
Judge agreements by meaning, checkability, and right altitude (substitution test
and 4-way sort in `docs/writing-guide.md`) — do not impose legacy Protocol v3
stamps (`DRAFT`/`FROZEN`/`Freeze Bar`), `IDIOM`/`NOT-ASSERTABLE` jargon, rigid
templates, or inline `file:line`/SHA dumps in contracts.

Compatibility entry points:
- `converge:protocol-authority` — review against `microsoft/amplifier-converge`
- `converge:negotiator` — frame options, trade-offs, and owner decisions
- `converge:proposal-drafter` — draft reviewable direction or contract changes
- `converge:reconciler` — verify repo reality against agreed promises
- `/mode converge-manager` — opt-in manager mode and methodology skills

The legacy `hooks-candidate-guard` hook activates only on files stamped `(FROZEN`
or `RATIFIED`; respect any guard refusal and never bypass it.
