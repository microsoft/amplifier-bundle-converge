# Contracts index (compatibility repository)

> **Authoritative methodology contracts:**
> The six contracts defining the Converge methodology live in
> **[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**:
>
> - [`contracts/shared-direction-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/shared-direction-contract.md)
> - [`contracts/system-design-and-decomposition-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/system-design-and-decomposition-contract.md)
> - [`contracts/ownership-and-collaboration-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/ownership-and-collaboration-contract.md)
> - [`contracts/execution-and-recovery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/execution-and-recovery-contract.md)
> - [`contracts/verification-and-delivery-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/verification-and-delivery-contract.md)
> - [`contracts/feedback-and-learning-contract.md`](https://github.com/microsoft/amplifier-converge/blob/main/contracts/feedback-and-learning-contract.md)
>
> For authoring and reviewing contracts — including the substitution test and
> 4-way sort — see
> [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md)
> and
> [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md).

## Archived bundle-local contracts (`contracts/*.v1.md`)

The files under `contracts/` in **this** repository (`composition.v1.md`,
`operation.v1.md`, `documents.v1.md`, and the `experience*.v1.md` /
`platform-*.v1.md` app family) are **archived historical Protocol v3 artifacts**
from this bundle's earlier companion app and ratchet design. They are retained
here only for legacy tooling and regression tests (`ledger/rows.yaml`,
`tests/test_whether_a_promise_is_kept.py`, and
`modules/hooks-candidate-guard/tests/test_guard.py`) and are **not** the
governing Converge methodology.

Do not copy their Protocol v3 anatomy (`DRAFT`/`FROZEN` heading stamps, Freeze
Bar, `IDIOM`/`NOT-ASSERTABLE` matrices, rigid 5-section templates, or mandatory
`<contract>.vN-candidate.md` sibling files) into new projects; follow
`microsoft/amplifier-converge` instead. Optional lightweight starter templates
aligned with `microsoft/amplifier-converge` are in
[`docs/workspace-template/`](workspace-template/README.md).
