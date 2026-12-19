---
name: seam-test
description: >
  Use when deciding whether a boundary warrants a shared contract, how to decompose
  parts cleanly, and what level of detail belongs in a contract vs an inventory or
  evidence record. Applies microsoft/amplifier-converge's System Design and
  Decomposition contract, Shared Direction contract, and docs/writing-guide.md
  (including the substitution test and 4-way sort).
version: 1.0.0
---

# Choosing boundaries and the right altitude

Authoritative sources in `microsoft/amplifier-converge`:
- [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md)
- [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md)
- [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md)
- [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md)

## 1. Does this boundary warrant a contract?

Ask who relies on it: if a silent change here would break another owner's component,
client, workflow, or shared expectation, specify the connection in a contract (what
each part provides, requires, and guarantees, including relevant failure behavior and
compatibility checks). Internal choices that affect only one owner stay local with
tests rather than becoming contracts.

Keep shared commitments in one authoritative home and link to them rather than
copying guidance across repositories.

## 2. Apply the substitution test (`docs/writing-guide.md`)

When an agreement defines a replaceable boundary, ask:

> Could another conforming implementation satisfy every promised outcome without
> editing the vision or contract — and without inheriting the first implementation's
> internal shape or evidence log?

If yes, specify the **role, public interaction, observable guarantees, and failure
behavior** rather than naming a particular tool, runtime, or repository.

## 3. Sort named details four ways (`docs/writing-guide.md`)

1. **Commitments** — standards, security boundaries, compatibility targets, or
   deliberate product/architecture bets: **keep**, with explicit scope, reason,
   and reconsideration trigger where uncertain.
2. **Examples** — **keep** only when explicitly labeled as examples.
3. **Locators** — which repository, tool, or package fills a replaceable role today:
   **move to an inventory or map** (e.g., `family.toml`, `components/README.md`).
4. **Evidence** — commit SHAs, `file:line` citations, benchmark measurements, PR
   receipts: **keep in PR descriptions, proposals, or linked non-normative evidence
   records**, never inline inside contract prose.

## 4. Protect intentional specificity

A single-product, compatibility, or platform-specific agreement does **not** need
artificial abstractions when specificity is genuinely what people need to agree on.
Check both directions (`guides/reviewer-guide.md`, *Replacing or adding an
implementation*).
