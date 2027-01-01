#!/usr/bin/env python3
"""Generate CP4 study specs (solo-scoring, ranking, partners, break-even) and solo-scenario.json.

All study inputs use SHA-256 pins and separate Tier-2 physics3d (solo-scoring) from
Tier-1 kinematic (ranking, partners, break-even) with zero engine pooling.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
STUDIES_DIR = KICKOFF / "studies"
CONTEXTS_DIR = KICKOFF / "contexts"
KERNEL_REV = "a699226350fba90b66a172639b793497039a79f5"
MATCH_SECONDS = 150


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pin(target: Path, relative_to: Path) -> dict:
    rel = Path(os.path.relpath(target.resolve(), relative_to.resolve())).as_posix()
    return {"file": rel, "sha256": sha256_file(target)}


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")


def write_solo_scenario() -> Path:
    base = json.loads((KICKOFF / "scenario.json").read_text(encoding="utf-8"))
    solo = {
        **base,
        "id": "power-up-2018-solo",
        "title": "2018 FIRST POWER UP Solo B1 Evaluation",
        "scope": "cp4-solo-b1",
        "corridorGraph": "../corridor-graph.json",
        "robots": [r for r in base["robots"] if r["id"] == "B1"],
    }
    out = STUDIES_DIR / "solo-scenario.json"
    write_json(out, solo)
    return out


def write_extra_contexts() -> dict[str, Path]:
    """Create counter-defense, regional-median, and partner-set ecosystem JSONs."""
    CONTEXTS_DIR.mkdir(parents=True, exist_ok=True)

    def slot(bot_name: str, behavior_name: str, driver: str = "veteran", archetype_id: str | None = None) -> dict:
        entry = {
            "bot": f"../bots/{bot_name}.json",
            "behavior": f"../behaviors/{behavior_name}.json",
            "driver": driver,
        }
        if archetype_id:
            entry["archetypeId"] = archetype_id
        return entry

    ecos = {
        "counter-defense-denier": {
            "schema": "agent-frc/concept-ecosystem@1",
            "id": "counter-defense-denier",
            "name": "Counter-Defense Opponent Switch Denial",
            "basis": "Tests B1 inside scale-dominance against an opponent fielding a dedicated Switch/Exchange zone denier alongside two Scale/Switch scorers.",
            "slots": {
                "B2": slot("scale-switch-cycler", "cycler-climb", "veteran", "scale-switch-cycler"),
                "B3": slot("scale-rung-climber", "cycler-climb", "veteran", "scale-rung-climber"),
                "R1": slot("scale-switch-cycler", "cycler-climb", "veteran", "scale-switch-cycler"),
                "R2": slot("switch-vault-banker", "cycler-park", "veteran", "switch-vault-banker"),
                "R3": slot("switch-denier", "zone-denier", "veteran", "switch-denier"),
            },
        },
        "partner-weak": {
            "schema": "agent-frc/concept-ecosystem@1",
            "id": "partner-weak",
            "name": "Weak / Rookie Partners (Park + Denier)",
            "basis": "B2 is a low-CG Switch+Vault rookie parker; B3 is a rookie zone denier. Tests B1's solo carry value for Scale + Rung climb.",
            "slots": {
                "B2": slot("switch-vault-banker", "cycler-park", "rookie", "switch-vault-banker"),
                "B3": slot("vault-specialist", "cycler-park", "rookie", "vault-specialist"),
                "R1": slot("scale-switch-cycler", "cycler-climb", "veteran", "scale-switch-cycler"),
                "R2": slot("switch-vault-banker", "cycler-park", "veteran", "switch-vault-banker"),
                "R3": slot("scale-rung-climber", "cycler-climb", "veteran", "scale-rung-climber"),
            },
        },
        "partner-strong": {
            "schema": "agent-frc/concept-ecosystem@1",
            "id": "partner-strong",
            "name": "Strong Scale + Climb Partners (Elite)",
            "basis": "B2 and B3 are both strong climbing Scale robots (elite drivers). Tests endgame/LEVITATE cap saturation and Scale diminishing returns.",
            "slots": {
                "B2": slot("scale-switch-cycler", "cycler-climb", "elite", "scale-switch-cycler"),
                "B3": slot("scale-rung-climber", "cycler-climb", "elite", "scale-rung-climber"),
                "R1": slot("scale-switch-cycler", "cycler-climb", "veteran", "scale-switch-cycler"),
                "R2": slot("switch-vault-banker", "cycler-park", "veteran", "switch-vault-banker"),
                "R3": slot("scale-rung-climber", "cycler-climb", "veteran", "scale-rung-climber"),
            },
        },
        "partner-mixed": {
            "schema": "agent-frc/concept-ecosystem@1",
            "id": "partner-mixed",
            "name": "Mixed Partners (1 Scale Climber + 1 Vault Banker)",
            "basis": "Typical regional mix: B2 handles Scale/Switch+Climb, B3 banks Switch/Vault and parks.",
            "slots": {
                "B2": slot("scale-rung-climber", "cycler-climb", "veteran", "scale-rung-climber"),
                "B3": slot("vault-specialist", "cycler-park", "veteran", "vault-specialist"),
                "R1": slot("scale-switch-cycler", "cycler-climb", "veteran", "scale-switch-cycler"),
                "R2": slot("switch-vault-banker", "cycler-park", "veteran", "switch-vault-banker"),
                "R3": slot("scale-rung-climber", "cycler-climb", "veteran", "scale-rung-climber"),
            },
        },
        "partner-vault-heavy": {
            "schema": "agent-frc/concept-ecosystem@1",
            "id": "partner-vault-heavy",
            "name": "Vault-Heavy Partners (No Partner Climbs)",
            "basis": "Both B2 and B3 focus on Exchange/Vault Power Ups and Switch with no climbing hardware, stressing B1's climb vs cycle value.",
            "slots": {
                "B2": slot("switch-vault-banker", "cycler-park", "veteran", "switch-vault-banker"),
                "B3": slot("vault-specialist", "cycler-park", "veteran", "vault-specialist"),
                "R1": slot("scale-switch-cycler", "cycler-climb", "veteran", "scale-switch-cycler"),
                "R2": slot("switch-vault-banker", "cycler-park", "veteran", "switch-vault-banker"),
                "R3": slot("scale-rung-climber", "cycler-climb", "veteran", "scale-rung-climber"),
            },
        },
    }

    paths: dict[str, Path] = {}
    for eco_id, doc in ecos.items():
        p = CONTEXTS_DIR / f"{eco_id}.json"
        write_json(p, doc)
        paths[eco_id] = p
    return paths


def role_entries() -> list[dict]:
    specs = [
        ("elevator-swerve-scale", "cycler-climb", "Linear-elevator swerve Scale + Switch cycler with 2.13 m Rung climb."),
        ("elevator-tank-scale", "cycler-climb", "Differential (tank) drivetrain baseline matching linear-elevator Scale reach and Rung climb."),
        ("dualfaces-passthrough-cycler", "cycler-climb", "Dual-face (front/back) pass-through elevator swerve cycler with 2.13 m Rung climb."),
        ("compact-switch-vault", "cycler-park", "Low-CG fast Switch + Exchange/Vault banker with Platform park endgame."),
        ("pivot-arm-contester", "cycler-climb", "Dual-face pivoting-arm Scale + Switch contester with extended standoff reach and Rung climb."),
        ("sprinter-no-climb", "cycler-park", "Max-throughput lightweight swerve Scale/Switch/Vault sprinter omitting climb hardware."),
    ]
    out = []
    for cid, beh, basis in specs:
        out.append({
            "id": cid,
            "basis": basis,
            "concept": pin(KICKOFF / "concepts" / f"{cid}.json", STUDIES_DIR),
            "behavior": pin(KICKOFF / "behaviors" / f"{beh}.json", STUDIES_DIR),
        })
    return out


def build_all(targets: set[str]) -> None:
    solo_scen = write_solo_scenario()
    extra_ecos = write_extra_contexts()
    roles = role_entries()
    eco_champ = KICKOFF / "ecosystems" / "emergent-champion-mirror.json"
    eco_counter = KICKOFF / "ecosystems" / "emergent-best-counter.json"
    eco_rookie = KICKOFF / "ecosystems" / "quals-rookie-pressure.json"

    if "solo-scoring" in targets:
        doc = {
            "schema": "agent-frc/concept-study@2",
            "side": "blue",
            "mode": "physics3d",
            "kernelRevision": KERNEL_REV,
            "seconds": MATCH_SECONDS,
            "id": "solo-scoring",
            "basis": "Tier-2 3D MuJoCo solo B1 evaluation (seeds 1-2) across all 6 contrasting 2018 concept@1 candidates.",
            "seeds": [1, 2],
            "roles": roles,
            "contexts": [
                {
                    "id": "solo",
                    "scenario": "solo-scenario.json",
                    "slot": "B1",
                    "basis": "Solo B1 run on the curated 2018 field (Switch, Scale, Exchange/Vault, Platform/Rung).",
                }
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "elevator-tank-scale",
            "solo": True,
            "strictQc": True,
        }
        write_json(STUDIES_DIR / "solo-scoring.json", doc)

    if "ranking" in targets:
        doc = {
            "schema": "agent-frc/concept-study@2",
            "side": "blue",
            "mode": "kinematic",
            "kernelRevision": KERNEL_REV,
            "seconds": MATCH_SECONDS,
            "id": "ranking",
            "basis": "Tier-1 paired kinematic ranking across CP3a exported ecosystems plus Switch/Exchange counter-defense (4 contexts x 4 seeds = 96 matches; kept strictly separate from Tier-2 physics3d).",
            "seeds": [1, 2, 3, 4],
            "roles": roles,
            "contexts": [
                {
                    "id": "emergent-champion-mirror",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "ecosystem": pin(eco_champ, STUDIES_DIR),
                    "basis": "CP3a #1 emergent alliance mirror (scale-dominance vs scale-dominance, veteran).",
                },
                {
                    "id": "emergent-best-counter",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "ecosystem": pin(eco_counter, STUDIES_DIR),
                    "basis": "CP3a best counter matchup (scale-dominance vs vault-switch-rush, veteran).",
                },
                {
                    "id": "quals-rookie-pressure",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "ecosystem": pin(eco_rookie, STUDIES_DIR),
                    "basis": "Week-1 qualification pressure with rookie/erratic execution faults.",
                },
                {
                    "id": "counter-defense-denier",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "ecosystem": pin(extra_ecos["counter-defense-denier"], STUDIES_DIR),
                    "basis": "Opponent fields a dedicated Switch/Exchange zone denier alongside two scorers.",
                },
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "elevator-tank-scale",
            "strictQc": False,
        }
        write_json(STUDIES_DIR / "ranking.json", doc)

    if "partners" in targets:
        doc = {
            "schema": "agent-frc/concept-study@2",
            "side": "blue",
            "mode": "kinematic",
            "kernelRevision": KERNEL_REV,
            "seconds": MATCH_SECONDS,
            "id": "partners",
            "basis": "Partner versatility across 4 partner compositions plus base scenario pair (seeds 1-2, Tier-1 kinematic).",
            "seeds": [1, 2],
            "roles": roles,
            "contexts": [
                {
                    "id": "regional-base",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "basis": "Base curated 2018 scenario (B2 switch-vault-banker, B3 scale-rung-climber).",
                }
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "elevator-tank-scale",
            "partnerSets": [
                {
                    "id": "weak",
                    "basis": "Rookie Switch+Vault and Vault specialist partners (no partner climb).",
                    "ecosystem": pin(extra_ecos["partner-weak"], STUDIES_DIR),
                },
                {
                    "id": "strong",
                    "basis": "Elite Scale+Switch and Scale+Rung climbing partners.",
                    "ecosystem": pin(extra_ecos["partner-strong"], STUDIES_DIR),
                },
                {
                    "id": "mixed",
                    "basis": "One Scale+Rung climber plus one Exchange/Vault specialist.",
                    "ecosystem": pin(extra_ecos["partner-mixed"], STUDIES_DIR),
                },
                {
                    "id": "vault-heavy",
                    "basis": "Two Exchange/Vault/Switch non-climbing partners.",
                    "ecosystem": pin(extra_ecos["partner-vault-heavy"], STUDIES_DIR),
                },
            ],
            "strictQc": False,
        }
        write_json(STUDIES_DIR / "partners.json", doc)

    if "break-even" in targets:
        doc = {
            "schema": "agent-frc/concept-study@2",
            "side": "blue",
            "mode": "kinematic",
            "kernelRevision": KERNEL_REV,
            "seconds": MATCH_SECONDS,
            "id": "break-even",
            "basis": "One-at-a-time break-even sweeps across Scale lift rate, drive top speed, intake/release cadence, and climb time (regional base, seeds 1-2, Tier-1 kinematic).",
            "seeds": [1, 2],
            "roles": roles,
            "contexts": [
                {
                    "id": "emergent-champion-mirror",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "ecosystem": pin(eco_champ, STUDIES_DIR),
                    "basis": "Sweeps anchored inside the CP3a emergent champion mirror.",
                }
            ],
            "conceptSweeps": {
                "defaults": False,
                "axes": {
                    "elevator-swerve-scale": [
                        {"pointer": "/outputs/0/place/liftRate/value", "values": [1.0, 1.4, 1.8, 2.3]},
                        {"pointer": "/drive/topSpeed/value", "values": [11.0, 12.8, 14.1, 15.5]},
                        {"pointer": "/endgame/climbTime/value", "values": [2.0, 3.2, 5.0, 7.2]},
                    ],
                    "elevator-tank-scale": [
                        {"pointer": "/drive/topSpeed/value", "values": [11.0, 12.5, 13.5, 15.5]},
                        {"pointer": "/outputs/0/place/liftRate/value", "values": [1.0, 1.4, 1.8, 2.3]},
                    ],
                    "dualfaces-passthrough-cycler": [
                        {"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.25, 0.35, 0.55, 0.80]},
                        {"pointer": "/inputs/0/secondsPerPiece/value", "values": [0.35, 0.48, 0.80, 1.20]},
                    ],
                    "compact-switch-vault": [
                        {"pointer": "/drive/topSpeed/value", "values": [12.0, 14.0, 15.1, 16.5]},
                    ],
                    "pivot-arm-contester": [
                        {"pointer": "/outputs/0/place/liftRate/value", "values": [1.0, 1.4, 1.65, 2.2]},
                    ],
                    "sprinter-no-climb": [
                        {"pointer": "/drive/topSpeed/value", "values": [12.5, 14.2, 15.6, 16.8]},
                    ],
                },
            },
            "referenceCandidate": "elevator-tank-scale",
            "strictQc": False,
        }
        write_json(STUDIES_DIR / "break-even.json", doc)

    # Also write a clean Switch/Vault-vs-Scale priority trade-off study (separate scenario context)
    if "scale-vs-vault" in targets:
        base_scen = json.loads((KICKOFF / "scenario.json").read_text(encoding="utf-8"))
        # Variant prioritizing Switch+Vault over Scale for BLUE B1/B2/B3
        sv_scen = json.loads(json.dumps(base_scen))
        sv_scen["id"] = "power-up-2018-sv-priority"
        sv_scen["corridorGraph"] = "../corridor-graph.json"
        for t in sv_scen["scoringTargets"]["BLUE"]:
            if "scale" in t["targetId"]:
                t["priority"] = 1.0
            elif "switch" in t["targetId"] and t["targetId"].startswith("blue-"):
                t["priority"] = 4.5
            elif "exchange" in t["targetId"]:
                t["priority"] = 5.0
        sv_path = STUDIES_DIR / "scenario-switch-vault-priority.json"
        write_json(sv_path, sv_scen)

        doc = {
            "schema": "agent-frc/concept-study@2",
            "side": "blue",
            "mode": "kinematic",
            "kernelRevision": KERNEL_REV,
            "seconds": MATCH_SECONDS,
            "id": "scale-vs-vault",
            "basis": "Strategic ownership value sweep comparing Scale-led vs Switch+Vault-led priority policies across the 6 candidates (2 contexts x 2 seeds, Tier-1 kinematic).",
            "seeds": [1, 2],
            "roles": roles,
            "contexts": [
                {
                    "id": "scale-priority",
                    "scenario": "../scenario.json",
                    "slot": "B1",
                    "ecosystem": pin(eco_champ, STUDIES_DIR),
                    "basis": "Scale-led scoring priority (Scale 4.0 > Switch 3.0 > Exchange 2.5).",
                },
                {
                    "id": "switch-vault-priority",
                    "scenario": "scenario-switch-vault-priority.json",
                    "slot": "B1",
                    "ecosystem": pin(eco_champ, STUDIES_DIR),
                    "basis": "Switch+Vault-led scoring priority (Exchange 5.0 > Switch 4.5 > Scale 1.0).",
                },
            ],
            "conceptSweeps": {"defaults": False, "axes": {}},
            "referenceCandidate": "elevator-tank-scale",
            "strictQc": False,
        }
        write_json(STUDIES_DIR / "scale-vs-vault.json", doc)


def main() -> None:
    all_targets = {"solo-scoring", "ranking", "partners", "break-even", "scale-vs-vault"}
    targets = set(sys.argv[1:]) if len(sys.argv) > 1 else all_targets
    build_all(targets)


if __name__ == "__main__":
    main()
