#!/usr/bin/env python3
"""Write the 6 contrasting 2018 FIRST POWER UP concept@1 candidates under kickoff/concepts/.

All historical priors referenced in basis strings are strictly pre-2018 (maxSeasonSeen=2017).
Zero 2018+ team numbers, robot names, or championship references are included.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONCEPTS_DIR = ROOT / "kickoff" / "concepts"
BEHAVIORS_DIR = ROOT / "kickoff" / "behaviors"


def qty(value: float, unit: str, basis: str, label: str = "assumed") -> dict:
    return {"value": value, "unit": unit, "label": label, "basis": basis}


def rng(lo: float, hi: float, unit: str, basis: str, label: str = "assumed") -> dict:
    return {"min": lo, "max": hi, "unit": unit, "label": label, "basis": basis}


def rear_chamfer(fractions: tuple[float, float] = (0.1, 0.1)) -> dict:
    return {"kind": "rear-chamfer", "shortSideFractions": [fractions[0], fractions[1]]}


def build_concepts() -> list[dict]:
    return [
        # 1. High-reach linear-elevator Scale + Switch + 2.13 m Rung climber (swerve default)
        {
            "schema": "frc-design-kernel/concept@1",
            "id": "elevator-swerve-scale",
            "name": "Linear-Elevator Swerve Scale + Rung Climber",
            "basis": (
                "Primary CP3b candidate implementing the CP3a-selected scale-switch-cycler role: "
                "four-module swerve, two-stage linear elevator reaching the ~1.90 m Scale plate, "
                "Switch placement, Exchange banking, and 2.13 m Rung winch climb."
            ),
            "body": {
                "frameLength": qty(28.0, "in", "0.7112 m square-enclosing rear-chamfer frame well within 120 in (3.048 m) perimeter limit"),
                "frameWidth": qty(28.0, "in", "0.7112 m width leaving symmetric bumper clearance and elevator packaging"),
                "bumper": qty(3.15, "in", "0.080 m standard bumper depth with mitered rear-chamfer backing/cover"),
                "stowedHeight": qty(48.0, "in", "1.219 m stowed height inside 55 in (1.397 m) starting height limit"),
                "maxHeight": qty(96.5, "in", "2.451 m extended height; no in-play height limit beyond starting configuration"),
                "maxReach": qty(12.0, "in", "0.305 m horizontal extension clearing bumpers and plate lip"),
                "groundClearance": qty(2.0, "in", "0.051 m carpet clearance including cable-protector traversal"),
                "frameProfile": rear_chamfer((0.1, 0.1)),
            },
            "mass": rng(97.0, 113.5, "lb", "44.0-51.5 kg target within 120 lb (54.43 kg) limit; pre-2018 range 110-115 lb"),
            "drive": {
                "type": "swerve",
                "topSpeed": qty(14.1, "ft/s", "4.30 m/s loaded top speed within pre-2018 6-19.6 ft/s envelope"),
                "accel": qty(4.3, "m/s2", "Carpet traction limited swerve acceleration"),
                "rotation": qty(295.0, "deg/s", "Loaded yaw rate for Switch/Scale/Exchange alignments"),
            },
            "inputs": [
                {
                    "id": "cube-intake",
                    "face": "front",
                    "pieces": ["power-cube"],
                    "width": qty(0.50, "m", "Roller-contact intake aperture for 0.33 m fabric-covered cube"),
                    "extension": qty(0.16, "m", "Deploying intake arm beyond front bumper"),
                    "headingTolerance": qty(35.0, "deg", "Roller centering tolerance on angled floor cubes"),
                    "secondsPerPiece": qty(0.50, "s", "Within pre-2018 box pickup envelope (0.4-1.7 s)"),
                    "requiresStop": False,
                    "acquireHeight": rng(0.0, 0.41, "m", "Floor cube acquisition band"),
                }
            ],
            "storage": {
                "capacity": {
                    "power-cube": qty(1, "pieces", "In-play per-robot possession limit (1 POWER CUBE)", "required"),
                },
                "transferTime": qty(0.18, "s", "Intake-to-elevator carriage handoff"),
            },
            "outputs": [
                {
                    "id": "elevator-place",
                    "face": "front",
                    "kind": "place",
                    "pieces": ["power-cube"],
                    "secondsPerPiece": qty(0.40, "s", "Within pre-2018 box release envelope (0.3-0.7 s)"),
                    "requiresStop": True,
                    "successFraction": qty(0.96, "1", "Guided linear-carriage placement reliability"),
                    "place": {
                        "standOff": rng(0.05, 0.28, "m", "Plate-lip standoff clearance"),
                        "headingTolerance": qty(15.0, "deg", "Front-face plate alignment tolerance"),
                        "releaseHeight": rng(0.20, 2.35, "m", "Covers Exchange (0.25 m), Switch (0.61 m), and Scale (~1.90 m + margin)"),
                        "liftRate": qty(1.80, "m/s", "Two-stage elevator speed matching pre-2018 0.46-1.7 s lift envelope"),
                    },
                }
            ],
            "concurrency": {"intakeWhileScoring": False},
            "endgame": {
                "climbTime": qty(3.2, "s", "Within pre-2018 winch climb envelope (1.67-7.6 s, median 3.32 s)"),
                "reachHeight": qty(2.20, "m", "Hook deployment reaching 2.134 m Rung with margin"),
            },
        },
        # 2. High-reach linear-elevator Scale + Switch + 2.13 m Rung climber (differential / tank baseline)
        {
            "schema": "frc-design-kernel/concept@1",
            "id": "elevator-tank-scale",
            "name": "Linear-Elevator Tank Scale + Rung Climber",
            "basis": (
                "Lower-complexity differential (tank) drivetrain ablation baseline matching the linear-elevator "
                "Scale reach and Rung climb envelope of elevator-swerve-scale to quantify swerve vs tank trade-offs "
                "on 2018 Switch/Scale/Exchange alignments."
            ),
            "body": {
                "frameLength": qty(28.0, "in", "0.7112 m square-enclosing rear-chamfer frame inside 120 in perimeter limit"),
                "frameWidth": qty(28.0, "in", "0.7112 m width housing tank gearboxes and elevator base"),
                "bumper": qty(3.15, "in", "0.080 m standard bumper depth with rear-chamfer backing"),
                "stowedHeight": qty(48.0, "in", "1.219 m stowed height inside 55 in (1.397 m) starting height limit"),
                "maxHeight": qty(96.5, "in", "2.451 m extended height reaching Scale plate and Rung"),
                "maxReach": qty(12.0, "in", "0.305 m horizontal extension clearing bumpers"),
                "groundClearance": qty(2.0, "in", "0.051 m carpet clearance"),
                "frameProfile": rear_chamfer((0.1, 0.1)),
            },
            "mass": rng(97.0, 114.5, "lb", "44.0-51.9 kg target within 120 lb (54.43 kg) limit; pre-2018 tank range 110-115 lb"),
            "drive": {
                "type": "differential",
                "topSpeed": qty(13.5, "ft/s", "4.11 m/s loaded tank speed within pre-2018 6-19.6 ft/s envelope"),
                "accel": qty(4.0, "m/s2", "Six-wheel traction drive acceleration"),
                "rotation": qty(240.0, "deg/s", "Differential turn-in-place loaded yaw rate"),
            },
            "inputs": [
                {
                    "id": "cube-intake",
                    "face": "front",
                    "pieces": ["power-cube"],
                    "width": qty(0.50, "m", "Roller-contact intake aperture for 0.33 m cube"),
                    "extension": qty(0.16, "m", "Deploying intake arm beyond front bumper"),
                    "headingTolerance": qty(30.0, "deg", "Slightly tighter alignment on non-holonomic approach"),
                    "secondsPerPiece": qty(0.52, "s", "Within pre-2018 box pickup envelope (0.4-1.7 s)"),
                    "requiresStop": False,
                    "acquireHeight": rng(0.0, 0.41, "m", "Floor cube acquisition band"),
                }
            ],
            "storage": {
                "capacity": {
                    "power-cube": qty(1, "pieces", "In-play per-robot possession limit (1 POWER CUBE)", "required"),
                },
                "transferTime": qty(0.18, "s", "Intake-to-elevator carriage handoff"),
            },
            "outputs": [
                {
                    "id": "elevator-place",
                    "face": "front",
                    "kind": "place",
                    "pieces": ["power-cube"],
                    "secondsPerPiece": qty(0.42, "s", "Within pre-2018 box release envelope (0.3-0.7 s)"),
                    "requiresStop": True,
                    "successFraction": qty(0.95, "1", "Guided carriage placement reliability on tank chassis"),
                    "place": {
                        "standOff": rng(0.05, 0.28, "m", "Plate-lip standoff clearance"),
                        "headingTolerance": qty(15.0, "deg", "Front-face plate alignment tolerance"),
                        "releaseHeight": rng(0.20, 2.35, "m", "Covers Exchange, Switch, and Scale heights"),
                        "liftRate": qty(1.80, "m/s", "Matched linear-elevator lift rate for fair drivetrain comparison"),
                    },
                }
            ],
            "concurrency": {"intakeWhileScoring": False},
            "endgame": {
                "climbTime": qty(3.0, "s", "Simple single-winch climb within pre-2018 1.67-7.6 s envelope"),
                "reachHeight": qty(2.20, "m", "Hook deployment reaching 2.134 m Rung with margin"),
            },
        },
        # 3. Dual-face pass-through elevator/arm Scale + Switch cycler + Rung climber
        {
            "schema": "frc-design-kernel/concept@1",
            "id": "dualfaces-passthrough-cycler",
            "name": "Dual-Face Pass-Through Scale + Switch Cycler",
            "basis": (
                "High-flexibility swerve concept with front+back dual-face pass-through scoring carriage "
                "reducing turn-around time between midfield cube pickup and Scale/Switch placement, plus 2.13 m Rung climb."
            ),
            "body": {
                "frameLength": qty(29.0, "in", "0.737 m length leaving interior pass-through clearance for 0.33 m cube"),
                "frameWidth": qty(27.2, "in", "0.691 m width; perimeter stays inside 120 in (3.048 m) limit"),
                "bumper": qty(3.15, "in", "0.080 m standard bumper depth with rear-chamfer backing"),
                "stowedHeight": qty(49.5, "in", "1.257 m stowed height inside 55 in (1.397 m) starting height limit"),
                "maxHeight": qty(97.5, "in", "2.477 m extended height for over-the-back Scale release"),
                "maxReach": qty(13.0, "in", "0.330 m dual-side carriage reach over bumpers"),
                "groundClearance": qty(2.0, "in", "0.051 m carpet clearance"),
                "frameProfile": rear_chamfer((0.1, 0.1)),
            },
            "mass": rng(101.0, 117.0, "lb", "45.8-53.1 kg mass allowing heavier dual-face wrist/elevator within 120 lb limit"),
            "drive": {
                "type": "swerve",
                "topSpeed": qty(13.9, "ft/s", "4.24 m/s loaded swerve speed accounting for higher superstructure mass"),
                "accel": qty(4.1, "m/s2", "Slightly gentler accel for higher stowed CG"),
                "rotation": qty(280.0, "deg/s", "Yaw rate; dual-face reduces need for 180 deg turns"),
            },
            "inputs": [
                {
                    "id": "cube-intake",
                    "face": "front",
                    "pieces": ["power-cube"],
                    "width": qty(0.52, "m", "Wide front roller intake feeding pass-through carriage"),
                    "extension": qty(0.16, "m", "Intake deployment reach"),
                    "headingTolerance": qty(35.0, "deg", "Acquisition heading tolerance"),
                    "secondsPerPiece": qty(0.48, "s", "Fast roller handoff within pre-2018 0.4-1.7 s envelope"),
                    "requiresStop": False,
                    "acquireHeight": rng(0.0, 0.41, "m", "Floor cube acquisition band"),
                }
            ],
            "storage": {
                "capacity": {
                    "power-cube": qty(1, "pieces", "In-play per-robot possession limit (1 POWER CUBE)", "required"),
                },
                "transferTime": qty(0.15, "s", "Direct pass-through roller carriage handoff"),
            },
            "outputs": [
                {
                    "id": "passthrough-place",
                    "faces": ["front", "back"],
                    "kind": "place",
                    "pieces": ["power-cube"],
                    "secondsPerPiece": qty(0.35, "s", "Fast bidirectional release within pre-2018 0.3-0.7 s envelope"),
                    "requiresStop": True,
                    "successFraction": qty(0.94, "1", "Small reliability penalty for extra wrist/flip articulation"),
                    "place": {
                        "standOff": rng(0.05, 0.30, "m", "Plate-lip standoff clearance on either scoring face"),
                        "headingTolerance": qty(18.0, "deg", "Dual-face alignment window"),
                        "releaseHeight": rng(0.20, 2.38, "m", "Covers Exchange, Switch, and high-side Scale on front or back"),
                        "liftRate": qty(1.90, "m/s", "High-speed elevator/flip carriage"),
                    },
                }
            ],
            "concurrency": {"intakeWhileScoring": False},
            "endgame": {
                "climbTime": qty(3.6, "s", "Winch climb slightly slower due to packaged dual-face wrist"),
                "reachHeight": qty(2.20, "m", "Hook deployment reaching 2.134 m Rung"),
            },
        },
        # 4. Low-CG fast Switch + Exchange/Vault banker (compact intake, Platform park)
        {
            "schema": "frc-design-kernel/concept@1",
            "id": "compact-switch-vault",
            "name": "Low-CG Fast Switch + Vault Banker (Park)",
            "basis": (
                "Ultra-low-CG compact swerve concept (stowed <= 0.66 m) abandoning Scale and Rung climb "
                "to maximize Switch ownership cycles, Exchange/Vault Power Up acceleration, and Platform park reliability."
            ),
            "body": {
                "frameLength": qty(27.0, "in", "0.686 m compact rear-chamfer frame for tight Exchange/Switch lanes"),
                "frameWidth": qty(27.0, "in", "0.686 m compact width well under 120 in perimeter limit"),
                "bumper": qty(3.15, "in", "0.080 m standard bumper depth with rear-chamfer backing"),
                "stowedHeight": qty(24.4, "in", "0.620 m low-clearance stowed profile (<= 0.66 m class)"),
                "maxHeight": qty(41.3, "in", "1.049 m short mast clearing Switch fence without Scale superstructure"),
                "maxReach": qty(10.0, "in", "0.254 m compact placement extension"),
                "groundClearance": qty(2.0, "in", "0.051 m carpet clearance"),
                "frameProfile": rear_chamfer((0.1, 0.1)),
            },
            "mass": rng(88.0, 102.5, "lb", "39.9-46.5 kg lightweight low-CG build with ample weight margin under 120 lb"),
            "drive": {
                "type": "swerve",
                "topSpeed": qty(15.1, "ft/s", "4.60 m/s fast swerve within pre-2018 6-19.6 ft/s envelope"),
                "accel": qty(4.6, "m/s2", "Lightweight chassis traction-limited acceleration"),
                "rotation": qty(325.0, "deg/s", "Snappy yaw rate enabled by low rotational inertia"),
            },
            "inputs": [
                {
                    "id": "compact-intake",
                    "face": "front",
                    "pieces": ["power-cube"],
                    "width": qty(0.52, "m", "Wide low-CG roller intake for rapid floor acquisition"),
                    "extension": qty(0.12, "m", "Short rigid deployment clearing bumper"),
                    "headingTolerance": qty(38.0, "deg", "Wide acquisition funnel"),
                    "secondsPerPiece": qty(0.42, "s", "Fast pickup near lower edge of pre-2018 0.4-1.7 s envelope"),
                    "requiresStop": False,
                    "acquireHeight": rng(0.0, 0.41, "m", "Floor cube acquisition band"),
                }
            ],
            "storage": {
                "capacity": {
                    "power-cube": qty(1, "pieces", "In-play per-robot possession limit (1 POWER CUBE)", "required"),
                },
                "transferTime": qty(0.12, "s", "Minimal internal path from intake to front ejector"),
            },
            "outputs": [
                {
                    "id": "low-place",
                    "face": "front",
                    "kind": "place",
                    "pieces": ["power-cube"],
                    "secondsPerPiece": qty(0.32, "s", "Fast horizontal belt/roller ejection into Exchange or Switch"),
                    "requiresStop": True,
                    "successFraction": qty(0.97, "1", "Simple low-height release minimizes drop/tip risk"),
                    "place": {
                        "standOff": rng(0.05, 0.28, "m", "Close Switch/Exchange standoff"),
                        "headingTolerance": qty(18.0, "deg", "Alignment tolerance"),
                        "releaseHeight": rng(0.15, 0.98, "m", "Covers Exchange (0.25 m) and Switch (0.61 m); excludes Scale"),
                        "liftRate": qty(1.40, "m/s", "Single-stage compact lift"),
                    },
                }
            ],
            "concurrency": {"intakeWhileScoring": False},
        },
        # 5. High-reach pivoting-arm Scale + Switch contester + Rung climber
        {
            "schema": "frc-design-kernel/concept@1",
            "id": "pivot-arm-contester",
            "name": "Pivoting-Arm Scale + Switch Contester",
            "basis": (
                "High-reach single-joint pivoting arm on swerve testing longer horizontal standoff reach "
                "for contested Scale deliveries and rear-arc placement flexibility against a linear elevator."
            ),
            "body": {
                "frameLength": qty(28.4, "in", "0.721 m length supporting pivot tower bracing within 120 in perimeter"),
                "frameWidth": qty(27.6, "in", "0.701 m width leaving room for arm gearbox and winch drum"),
                "bumper": qty(3.15, "in", "0.080 m standard bumper depth with rear-chamfer backing"),
                "stowedHeight": qty(45.3, "in", "1.151 m folded arm stowed height inside 55 in starting limit"),
                "maxHeight": qty(95.3, "in", "2.421 m vertical apex of pivoting arm"),
                "maxReach": qty(15.0, "in", "0.381 m extended standoff reach across bumper edge"),
                "groundClearance": qty(2.0, "in", "0.051 m carpet clearance"),
                "frameProfile": rear_chamfer((0.1, 0.1)),
            },
            "mass": rng(99.0, 115.5, "lb", "44.9-52.4 kg mass covering stiff arm extrusion and counterbalance springs"),
            "drive": {
                "type": "swerve",
                "topSpeed": qty(13.8, "ft/s", "4.21 m/s loaded swerve speed"),
                "accel": qty(4.0, "m/s2", "Conservative accel protecting elevated arm inertia"),
                "rotation": qty(275.0, "deg/s", "Yaw rate guarding against tip when arm is raised"),
            },
            "inputs": [
                {
                    "id": "arm-intake",
                    "face": "front",
                    "pieces": ["power-cube"],
                    "width": qty(0.48, "m", "End-effector claw/roller pickup mounted to arm tip"),
                    "extension": qty(0.18, "m", "Arm tip reach past bumper"),
                    "headingTolerance": qty(32.0, "deg", "Pickup alignment tolerance"),
                    "secondsPerPiece": qty(0.55, "s", "Arm swing-down pickup cycle within pre-2018 0.4-1.7 s envelope"),
                    "requiresStop": False,
                    "acquireHeight": rng(0.0, 0.41, "m", "Floor cube acquisition band"),
                }
            ],
            "storage": {
                "capacity": {
                    "power-cube": qty(1, "pieces", "In-play per-robot possession limit (1 POWER CUBE)", "required"),
                },
                "transferTime": qty(0.10, "s", "Direct tip-to-release; no intermediate transfer"),
            },
            "outputs": [
                {
                    "id": "pivot-place",
                    "faces": ["front", "back"],
                    "kind": "place",
                    "pieces": ["power-cube"],
                    "secondsPerPiece": qty(0.45, "s", "Within pre-2018 box release envelope (0.3-0.7 s)"),
                    "requiresStop": True,
                    "successFraction": qty(0.93, "1", "Longer moment arm increases deflection sensitivity on contested plates"),
                    "place": {
                        "standOff": rng(0.08, 0.36, "m", "Longer standoff reach easing crowded Scale approaches"),
                        "headingTolerance": qty(22.0, "deg", "Wider forgiving placement angle"),
                        "releaseHeight": rng(0.20, 2.32, "m", "Arc reaches Exchange, Switch, and Scale (~1.90 m)"),
                        "liftRate": qty(1.65, "m/s", "Effective vertical arc speed of pivoting arm"),
                    },
                }
            ],
            "concurrency": {"intakeWhileScoring": False},
            "endgame": {
                "climbTime": qty(3.4, "s", "Winch climb near pre-2018 median 3.32 s"),
                "reachHeight": qty(2.20, "m", "Arm/hook reaches 2.134 m Rung"),
            },
        },
        # 6. Max-throughput non-climbing Scale + Switch + Vault sprinter (LEVITATE / partner climb strategy)
        {
            "schema": "frc-design-kernel/concept@1",
            "id": "sprinter-no-climb",
            "name": "Max-Throughput Non-Climbing Scale Sprinter",
            "basis": (
                "Lightweight high-speed swerve sprinter omitting climb hardware to save mass and end-of-match "
                "cycle time, betting on LEVITATE (30 pts, 1 robot cap) or Platform park (5 pts) under the 3-credit endgame cap."
            ),
            "body": {
                "frameLength": qty(27.0, "in", "0.686 m lightweight rear-chamfer frame inside 120 in perimeter"),
                "frameWidth": qty(27.0, "in", "0.686 m compact footprint for agile midfield routing"),
                "bumper": qty(3.15, "in", "0.080 m standard bumper depth with rear-chamfer backing"),
                "stowedHeight": qty(45.0, "in", "1.143 m stowed height inside 55 in starting height limit"),
                "maxHeight": qty(93.7, "in", "2.380 m extended elevator height clearing Scale lip"),
                "maxReach": qty(11.5, "in", "0.292 m horizontal extension clearing bumpers"),
                "groundClearance": qty(2.0, "in", "0.051 m carpet clearance"),
                "frameProfile": rear_chamfer((0.1, 0.1)),
            },
            "mass": rng(90.0, 104.5, "lb", "40.8-47.4 kg mass budget omitting climber winch, hooks, and heavy tower steel"),
            "drive": {
                "type": "swerve",
                "topSpeed": qty(15.6, "ft/s", "4.75 m/s sprint speed within pre-2018 6-19.6 ft/s envelope"),
                "accel": qty(4.7, "m/s2", "High thrust-to-weight traction-limited acceleration"),
                "rotation": qty(330.0, "deg/s", "Fastest yaw agility across all 6 candidates"),
            },
            "inputs": [
                {
                    "id": "sprint-intake",
                    "face": "front",
                    "pieces": ["power-cube"],
                    "width": qty(0.50, "m", "Fast roller-contact intake"),
                    "extension": qty(0.15, "m", "Short rapid-deploy intake"),
                    "headingTolerance": qty(36.0, "deg", "Wide acquisition funnel for high-speed pickups"),
                    "secondsPerPiece": qty(0.40, "s", "Bottom of pre-2018 box pickup envelope (0.4-1.7 s)"),
                    "requiresStop": False,
                    "acquireHeight": rng(0.0, 0.41, "m", "Floor cube acquisition band"),
                }
            ],
            "storage": {
                "capacity": {
                    "power-cube": qty(1, "pieces", "In-play per-robot possession limit (1 POWER CUBE)", "required"),
                },
                "transferTime": qty(0.14, "s", "Minimal carriage handoff latency"),
            },
            "outputs": [
                {
                    "id": "sprint-place",
                    "face": "front",
                    "kind": "place",
                    "pieces": ["power-cube"],
                    "secondsPerPiece": qty(0.30, "s", "Fastest release at bottom of pre-2018 0.3-0.7 s envelope"),
                    "requiresStop": True,
                    "successFraction": qty(0.95, "1", "Fast carriage release reliability"),
                    "place": {
                        "standOff": rng(0.05, 0.28, "m", "Plate-lip standoff clearance"),
                        "headingTolerance": qty(15.0, "deg", "Front-face alignment tolerance"),
                        "releaseHeight": rng(0.20, 2.30, "m", "Covers Exchange, Switch, and Scale (~1.90 m)"),
                        "liftRate": qty(2.10, "m/s", "Lightweight high-speed elevator"),
                    },
                }
            ],
            "concurrency": {"intakeWhileScoring": False},
        },
    ]


def main() -> None:
    CONCEPTS_DIR.mkdir(parents=True, exist_ok=True)
    for concept in build_concepts():
        out = CONCEPTS_DIR / f"{concept['id']}.json"
        out.write_text(json.dumps(concept, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
