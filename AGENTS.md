# Standing rules for this repository

This repository (`microsoft/amplifier-bundle-converge`) is a **thin compatibility
wrapper** around the single authoritative Converge methodology at
**`https://github.com/microsoft/amplifier-converge`** (`docs/VISION.md`, the six
methodology contracts in `contracts/`, `docs/writing-guide.md`, and
`guides/{people,agent,reviewer}-guide.md`).

Read these rules before editing files in this repository.

## 1. Keep `microsoft/amplifier-converge` as the single methodology authority

- Active bundle guidance (`bundle.md`, `behaviors/converge.yaml`, `context/`,
  `agents/`, `skills/`, `modes/converge-manager.md`, and `docs/workspace-template/`)
  references `microsoft/amplifier-converge` rather than restating or inventing
  competing rules.
- Do **not** reintroduce retired Protocol v3 ceremony (`DRAFT`/`FROZEN` heading
  stamps, `Freeze Bar`, `IDIOM`/`NOT-ASSERTABLE` jargon, rigid 5-section contract
  templates, mandatory `<contract>.vN-candidate.md` files, or inline `file:line`/SHA
  evidence dumps in contracts) into active bundle files.
- Apply the **substitution test** and **4-way sort** from
  `microsoft/amplifier-converge/docs/writing-guide.md` when editing modular
  boundaries.

## 2. Preserve compatibility surfaces and archived fixtures

- **Archived locked files:** `docs/VISION.md`, `docs/PROTOCOL.md`, and the six
  archived `(FROZEN ...)` files in `contracts/` remain in this repository strictly
  as historical fixtures for `modules/hooks-candidate-guard/tests/test_guard.py`,
  `tests/test_whether_a_promise_is_kept.py`, and `.githooks/pre-push`. Leave them
  untouched unless an explicit change to those legacy fixtures is authorized.
  If a guard refuses a write, never route around it.
- **Pinned collaborative package:** `packages/collaborative/` has SHA-256-locked
  instruction tests in `packages/collaborative/tests/test_resources.py`. Do not
  modify those instruction resources unless performing an explicit versioned
  collaborative release.
- **No session-wide `spawn:` policy:** Never add a top-level `spawn:` block to
  `bundle.md` or `behaviors/converge.yaml`.
- **No always-on skills in `behaviors/converge.yaml`:** Skills belong in
  `modes/converge-manager.md` (`contributes.skills`), not registered always-on in
  the behavior.

## 3. Verification before committing or opening a PR

Run the repository checks and report what you actually observed (never claim a
result you did not observe):

- Lint: `uvx ruff@0.16.6 check --isolated --select E4,E7,E9,F .`
- Root tests: `python -m pytest tests/ -q --tb=short` (includes
  `tests/test_methodology_alignment.py`, `tests/test_manager_guidance.py`,
  `tests/test_the_skills_ride_with_the_mode.py`, and
  `tests/test_every_recipe_says_what_it_needs.py`)
- Candidate-guard tests: `cd modules/hooks-candidate-guard && uv run --frozen pytest tests/ -q --tb=short`
- Supervisor-entry tests: `python -m pytest modules/hooks-supervisor-entry/tests -q --tb=short`
- Collaborative tests: `python -m pytest packages/collaborative/tests evaluations/collaborative/tests -q`
- Bundle YAML structure: validate `bundle.md` frontmatter and `behaviors/*.yaml`.

## 4. App verification lessons (when touching `app/`)

- A browser test must enter Home, select its explicitly configured manager,
  and wait for the workspace before testing a surface or closing its console.
  Hidden DOM nodes and an intentionally invisible console's child boxes are
  not rendered UI; keep whole-page width and visible-console assertions.
  Initial hosted-PR discovery must follow normal manager selection, not a
  test-only refresh hook that can conceal missing production wiring.
- `page.route()` does not intercept a service worker's own fetches. Prove that
  fault injection happened, using a server-side fault or an explicitly
  worker-free context. A failed read's Retry must actually restore the document.
- A missing controller alone is not proof that service workers are unavailable:
  first registration may still be pending. Preserve fail-closed confirmation
  for existing/in-flight workers. Draft collaboration must use two distinct
  authenticated people while decisions, locking, priority, steering and terminal
  control remain restricted to the registered steward.
- Check every asynchronous continuation that can change the selected review:
  authority, list, detail, POST completion and its awaited read-back. A guard
  before the first await does not protect an outcome painted after a second one.
- An installed-child test claiming "no configuration" needs an isolated HOME
  and configuration environment, not merely a stripped PYTHONPATH. Keep real
  production precedence and exact workspace-discovery assertions intact.
