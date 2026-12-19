---
name: proposing-a-change
description: >
  Use when proposing a change to a project's vision, contract, or shared direction.
  Applies microsoft/amplifier-converge's Shared Direction contract, Ownership and
  Collaboration contract, and docs/writing-guide.md: make changes explicit,
  reviewable, and properly scoped without imposing retired Protocol v3 ceremonies.
version: 1.0.0
---

# Proposing a change to shared direction

Authoritative sources in `microsoft/amplifier-converge`:
- [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md)
- [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md)
- [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md)

## 1. Check whether the change needs owner agreement

- **Preserves existing promises within your authority:** act, verify, and coordinate
  integration — no direction proposal is needed (`ownership-and-collaboration-contract.md`).
- **Changes a shared promise, design commitment, or another owner's dependency:**
  propose the change explicitly before dependent implementation follows it
  (`shared-direction-contract.md` #4). Independent authorized work continues while
  the change is reviewed.

## 2. Make the proposal easy to review

Use the target repository's own workflow and house style (typically a focused pull
request or draft document — `shared-direction-contract.md` leaves file names,
storage, and approval tools open). Make four things easy to inspect:

1. **What changes** — clear diff or wording comparison against the current agreement.
2. **Why** — the supporting evidence, observation, or judgment (placed in the PR
   description, proposal note, or linked evidence record — not dumped inline into
   contract prose).
3. **Who is affected** — owners, consumers, and active work that must receive the
   new agreement once accepted.
4. **What remains open or unchanged** — clear blast-radius boundary.

Apply the **substitution test and 4-way sort** from `docs/writing-guide.md` so
modular boundaries stay implementation-agnostic while deliberate product commitments
remain explicit.

## 3. Respect repository-specific guards

A draft or PR is not acceptance; the appropriate owner(s) decide. If a target
repository explicitly uses `(FROZEN ...)` or `RATIFIED` lock stamps with a
candidate-file guard, write a sibling `<contract>.vN-candidate.md` file rather than
editing the locked file directly, and never bypass a guard refusal.

## 4. Carry accepted changes into active work

Once accepted, confirm affected owners and active work receive the updated agreement,
revise or end superseded work, and repeat any checks invalidated by the change
(`guides/agent-guide.md`, *Carry changed direction into active work*).
