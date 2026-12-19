"""Guardrails ensuring this compatibility bundle points to microsoft/amplifier-converge.

Active bundle surfaces (bundle.md, behaviors/converge.yaml, awareness/reference
context, agents, skills, manager mode, and starter templates) must reference
microsoft/amplifier-converge as the single authoritative methodology and must
not reintroduce retired Protocol v3 ceremonies (PROTOCOL.md / LEDGER-FORMAT.md
includes, freeze-bar, ledger-disposition, or mandatory FROZEN templates).
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]

METHODOLOGY_DOCS = (
    "docs/VISION.md",
    "contracts/shared-direction-contract.md",
    "contracts/system-design-and-decomposition-contract.md",
    "contracts/ownership-and-collaboration-contract.md",
    "contracts/execution-and-recovery-contract.md",
    "contracts/verification-and-delivery-contract.md",
    "contracts/feedback-and-learning-contract.md",
    "docs/writing-guide.md",
    "guides/people-guide.md",
    "guides/agent-guide.md",
    "guides/reviewer-guide.md",
)

ACTIVE_AGENTS = (
    "agents/protocol-authority.md",
    "agents/negotiator.md",
    "agents/proposal-drafter.md",
    "agents/reconciler.md",
)


def test_methodology_reference_lists_all_authoritative_docs_and_modularity_rules() -> None:
    ref = (REPO / "context/methodology-reference.md").read_text(encoding="utf-8")
    assert "https://github.com/microsoft/amplifier-converge" in ref
    for doc in METHODOLOGY_DOCS:
        assert doc in ref, f"Missing authoritative doc reference: {doc}"
    assert "substitution test" in ref.lower()
    assert "4-way sort" in ref.lower()


def test_active_agents_reference_methodology_and_never_load_retired_protocol() -> None:
    for rel in ACTIVE_AGENTS:
        text = (REPO / rel).read_text(encoding="utf-8")
        eager_text = re.sub(r"`[^`\n]+`", "", text)
        assert "@converge:context/methodology-reference.md" in eager_text, rel
        assert "@converge:docs/PROTOCOL.md" not in eager_text, rel
        assert "@converge:docs/LEDGER-FORMAT.md" not in eager_text, rel


def test_retired_protocol_v3_skills_are_removed_and_methodology_skill_exists() -> None:
    assert not (REPO / "skills/freeze-bar").exists()
    assert not (REPO / "skills/ledger-disposition").exists()
    skill = REPO / "skills/converge-methodology/SKILL.md"
    assert skill.is_file()
    text = skill.read_text(encoding="utf-8")
    assert "microsoft/amplifier-converge" in text
    for doc in METHODOLOGY_DOCS:
        assert doc in text, f"Missing authoritative doc in skill: {doc}"
    assert "substitution test" in text.lower()
    assert "4-way sort" in text.lower()


def test_active_skills_do_not_cite_protocol_or_ledger_format_as_law() -> None:
    for skill_path in sorted((REPO / "skills").glob("*/SKILL.md")):
        text = skill_path.read_text(encoding="utf-8")
        assert "docs/PROTOCOL.md" not in text, skill_path
        assert "docs/LEDGER-FORMAT.md" not in text, skill_path
        assert "microsoft/amplifier-converge" in text, skill_path


def test_bundle_behavior_awareness_and_mode_point_to_methodology_repo() -> None:
    for rel in (
        "bundle.md",
        "behaviors/converge.yaml",
        "context/converge-awareness.md",
        "modes/converge-manager.md",
    ):
        text = (REPO / rel).read_text(encoding="utf-8")
        assert "microsoft/amplifier-converge" in text, rel

    mode_text = (REPO / "modes/converge-manager.md").read_text(encoding="utf-8")
    mode = yaml.safe_load(mode_text.split("---", 2)[1])["mode"]
    assert "@converge:context/methodology-reference.md" in mode["contributes"]["context"]
    assert "@converge:skills/converge-methodology" in mode["contributes"]["skills"]
    assert "@converge:skills/freeze-bar" not in mode["contributes"]["skills"]
    assert "@converge:skills/ledger-disposition" not in mode["contributes"]["skills"]


def test_starter_templates_drop_protocol_v3_frozen_ceremony() -> None:
    contract = (REPO / "docs/workspace-template/CONTRACT.md.template").read_text(encoding="utf-8")
    vision = (REPO / "docs/workspace-template/VISION.md.template").read_text(encoding="utf-8")
    addendum = (REPO / "docs/workspace-template/AGENTS-addendum.md.template").read_text(
        encoding="utf-8"
    )
    for name, text in (("CONTRACT", contract), ("VISION", vision), ("AGENTS", addendum)):
        assert "microsoft/amplifier-converge" in text, name
        assert "(FROZEN" not in text, name
        assert "Freeze Bar" not in text, name
    assert "substitution test" in contract.lower()
    assert "4-way sort" in addendum.lower()
