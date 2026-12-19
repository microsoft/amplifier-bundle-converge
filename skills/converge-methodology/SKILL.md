---
name: converge-methodology
description: >
  Use when applying or reviewing the Converge methodology: points to the single
  authoritative source at microsoft/amplifier-converge (docs/VISION.md, the six
  methodology contracts, docs/writing-guide.md including the substitution test and
  4-way sort, and guides/{people,agent,reviewer}-guide.md) and clarifies that legacy
  Protocol v3 ceremonies are retired.
version: 1.0.0
---

# Converge methodology (`microsoft/amplifier-converge`)

The single authoritative source for Converge is
**[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**
(introduced at <https://microsoft.github.io/amplifier-converge/>).

## Read the source documents directly

- **Vision:** [`docs/VISION.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/VISION.md)
- **Writing & modularity guidance:** [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md)
- **Six methodology contracts:**
  1. [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md)
  2. [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md)
  3. [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md)
  4. [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md)
  5. [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md)
  6. [`contracts/feedback-and-learning-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/feedback-and-learning-contract.md)
- **Practical guides:**
  - [`guides/people-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/people-guide.md)
  - [`guides/agent-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/agent-guide.md)
  - [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md)

## Quick checks before writing or reviewing

1. **Judge by meaning, not templates** (`guides/reviewer-guide.md`): file names,
   headings, storage, and approval tools stay open.
2. **Apply the substitution test & 4-way sort** (`docs/writing-guide.md`):
   - On replaceable boundaries, check whether a second conforming implementation
     could satisfy every promised outcome without editing the vision or contract.
   - Keep **commitments** (with scope and reason) and explicitly labeled
     **examples**; keep **locators** in inventories/maps; keep **evidence**
     (commit SHAs, `file:line`, measurements) in PRs or linked evidence records.
   - Do not invent artificial abstractions where specificity is an intentional
     single-product, compatibility, or platform-specific commitment.
3. **Do not impose retired Protocol v3 ceremony:** do not add `DRAFT`/`FROZEN`
   heading stamps, `Freeze Bar` checklists, `IDIOM`/`NOT-ASSERTABLE` jargon, rigid
   5-section contract templates, or mandatory `<contract>.vN-candidate.md` files
   unless a target repository explicitly uses them.
