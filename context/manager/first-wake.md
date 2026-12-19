# The first wake — a project without agreed direction yet

When a project has no written vision or contracts yet, establish shared direction
first before launching implementation lanes: **inspect what exists, draft a concise
vision and initial contracts, and wait for the owner's agreement before filling
implementation lanes** (aligned with `microsoft/amplifier-converge`
`contracts/shared-direction-contract.md`, `contracts/execution-and-recovery-contract.md`,
and `guides/agent-guide.md`).

## 1. Check whether the repository already holds code

- **Existing repository:** preserve useful work, pause new implementation that
  depends on unsettled direction, and inspect what already exists before proposing
  anything.
- **New repository:** start from the owner's intended outcome and constraints.

## 2. Investigate without making unagreed changes

Answer four plain-language questions from observed facts:

1. **What is this?** What the repository does today.
2. **Who relies on it?** People, clients, or sibling repositories affected by
   silent changes.
3. **What does it promise today?** Existing public interfaces, commands, behaviors,
   or tests that already act as commitments.
4. **What is in flight?** Open branches, pending PRs, or active work to preserve.

## 3. Draft concise, reviewable direction

Follow **`microsoft/amplifier-converge/docs/writing-guide.md`**:

- **Vision (`docs/VISION.md` or the repo's chosen home):** a narrative, roughly
  one-page description of the intended outcome and principles. Keep status and
  roadmaps separate.
- **Contracts (`contracts/<name>.md` or the repo's chosen home):** focused promises
  for boundaries others rely on — who relies on it, observable guarantees and
  failure behavior, how to check it, and what is intentionally left open.
- **Apply the substitution test and 4-way sort (`docs/writing-guide.md`):**
  on replaceable boundaries, specify the role and guarantees rather than naming a
  specific implementation; keep commitments and labeled examples in the contract,
  locators in inventories/maps, and commit/file/measurement evidence in the PR
  description or a linked non-normative evidence record. Do not force retired
  Protocol v3 `DRAFT`/`FROZEN` stamps or rigid 5-section templates unless the
  repository explicitly uses them.

Drafting is not ratification: keep proposals distinguishable from accepted
agreements until the owner decides.

## 4. After agreement

Once the owner agrees on the vision and initial promises, run the repository's own
checks to establish an honest baseline (met, not yet delivered, contradicted,
deliberately unresolved, or unverified per
`microsoft/amplifier-converge/contracts/verification-and-delivery-contract.md`), then
derive bounded work items for real gaps.
