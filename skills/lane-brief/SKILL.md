---
name: lane-brief
description: >
  Use when scoping or briefing a bounded worker assignment, defining checkable
  acceptance criteria and falsifiers, and judging completion honestly. Applies
  microsoft/amplifier-converge's Execution and Recovery, Ownership and Collaboration,
  and Verification and Delivery contracts plus guides/agent-guide.md.
version: 1.0.0
---

# Briefing bounded work and judging completion honestly

Authoritative sources in `microsoft/amplifier-converge`:
- [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md)
- [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md)
- [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md)
- [`guides/agent-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/agent-guide.md)

`microsoft/amplifier-converge` leaves execution mechanisms (delegation, separate
working copies/worktrees, issue trackers, queues) open — choose what fits the host
and assignment while keeping every commitment below.

## 1. What a bounded brief includes

- **Gap and intended outcome:** which agreed promise or authorized request this
  serves and what usable result must exist when finished.
- **Owner, scope, and boundaries:** which files, components, or interfaces the
  worker owns, what stays off-limits, and any shared dependencies or integration
  owner.
- **Decision authority and limits:** what reversible choices the worker may make
  directly, what requires escalating, and relevant time, cost, or retry bounds.
- **Checkable acceptance and falsifiers:** concrete commands, user journeys, or
  artifacts that verify the promised outcome — and what would disprove the claim
  (a check that can pass while the promise is broken is insufficient).
- **Honesty gate (name what "not proven" looks like before work starts):**
  write the exact sentence the worker must be able to report when verification
  is incomplete or blocked (for example, *"no macOS host here, so verification
  is unit-level only, and the resolution must say so"* or a tool/guard refusal),
  and name where that sentence will be visible so the worker stops and reports
  plainly rather than fabricating a pass.

## 2. Parallel work and isolation

Arrange concurrent work so writers do not overwrite one another's changes or disrupt
shared test resources (for example, separate worktrees/branches or disjoint file
ownership). Establish ownership before execution so two workers do not unknowingly
claim the same task.

## 3. Judging completion honestly (`verification-and-delivery-contract.md`)

- **Verify beyond the producer's report:** independently inspect or rerun meaningful
  checks, then check the integrated result after combining parallel contributions.
- **Keep evidence inspectable:** record which promise was checked, against which
  version and conditions, who checked it, what was observed, and what remains
  uncertain or unverified.
- **Respect residuals and blockers:** an out-of-scope follow-up belongs recorded as a
  residual with its owner rather than crossing file ownership; a genuine blocker
  returns the cause, attempted remedies, preserved partial work, and next needed
  action.
- **Separate completion from release authority:** passing checks do not expand
  merge or release permissions.
