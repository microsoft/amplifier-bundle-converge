# Adopting Converge

The authoritative Converge methodology lives at
**[`microsoft/amplifier-converge`](https://github.com/microsoft/amplifier-converge)**
(introduced with short videos and starting prompts at
<https://microsoft.github.io/amplifier-converge/>).

**New setups do not need `amplifier-bundle-converge`.** Use the methodology repo
together with Amplifier's built-in capabilities (or any other agent environment).

## Recommended path (no bundle needed)

1. **Choose a real outcome and its owners.** Read
   [`guides/people-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/people-guide.md)
   to agree on responsibilities and the promises connecting them.
2. **Write a concise vision and focused contracts** where other owners or
   components rely on a boundary. Follow
   [`docs/writing-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/docs/writing-guide.md):
   - Aim for a narrative one-page vision and focused, checkable contracts.
   - On replaceable boundaries, apply the **substitution test** and **4-way sort**:
     keep **commitments** (with scope and reason) and explicitly labeled
     **examples** in the contract; put **locators** in inventories/maps; keep
     **evidence** (commit SHAs, `file:line`, measurements) in PRs or linked
     non-normative evidence records.
   - Keep deliberate specificity explicit in single-product or platform-specific
     agreements rather than inventing artificial abstractions.
3. **Give participating agents [`guides/agent-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/agent-guide.md)**
   (and optionally copy the lightweight templates from `docs/workspace-template/`).
4. **Review direction and combined results** using
   [`guides/reviewer-guide.md`](https://github.com/microsoft/amplifier-converge/blob/main/guides/reviewer-guide.md)
   — judging by meaning and checkability, not templates or vocabulary.

## Compatibility path (existing bundle users)

If an existing workflow still composes `amplifier-bundle-converge`, install the
thin compatibility behavior:

```
amplifier bundle add git+https://github.com/microsoft/amplifier-bundle-converge@main#subdirectory=behaviors/converge.yaml --app
```

You can verify that the compatibility mode is registered with:

```
uv run https://raw.githubusercontent.com/microsoft/amplifier-bundle-converge/main/scripts/adopt-check.py
```

When using the optional manager mode (`/mode converge-manager`), start from your
workspace root so any `.converge/<project>/` runtime state stays scoped to that
workspace. All active bundle agents (`protocol-authority`, `negotiator`,
`proposal-drafter`, `reconciler`) and skills (`converge-methodology`,
`seam-test`, `proposing-a-change`, `lane-brief`) now reference
`microsoft/amplifier-converge` directly and no longer impose retired Protocol v3
ceremonies.
