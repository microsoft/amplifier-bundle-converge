# Optional starter templates

These files are optional starting templates for repositories applying the
Converge methodology from
**[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**.
No Amplifier bundle is required to use them, and the methodology itself leaves
file names, formats, and approval tools open (`contracts/shared-direction-contract.md`).

| File | Optional starting point for | Notes |
| --- | --- | --- |
| `VISION.md.template` | `docs/VISION.md` | Narrative one-page vision (`docs/writing-guide.md`). |
| `CONTRACT.md.template` | `contracts/<name>.md` | Focused, checkable contract using the substitution test & 4-way sort (`docs/writing-guide.md`). |
| `AGENTS-addendum.md.template` | appended to `AGENTS.md` | Portable agent guidance aligned with `guides/agent-guide.md`. |
| `PINS.md.template` | `PINS.md` | Optional repository-specific hard facts. |
| `GOAL-FILE.md.template` | bounded worker brief | Legacy manager-mode lane brief template. |
| `MANAGER-BRIEF.md.template` | `MANAGER-BRIEF.md` | Portable manager brief template (Amplifier preflight labeled). |
| `converge-dir-README.md.template` | `<workspace>/.converge/README.md` | Legacy `.converge/` workspace state README. |
| `gitignore-addendum.txt` | workspace `.gitignore` | Ignores `.converge/` runtime state. |
| `pre-push-scan.sh` | `.githooks/pre-push` (optional, legacy) | Only needed if a repository explicitly opts into `(FROZEN ...)` lock stamps. |

See [`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)
(`guides/people-guide.md`, `guides/agent-guide.md`, `guides/reviewer-guide.md`,
and `docs/writing-guide.md`) for the authoritative methodology.
