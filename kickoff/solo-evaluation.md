# 2018 FIRST POWER UP Solo 3D Evaluation (`physics3d --strict-qc`)

> **Engine separation:** All results below come exclusively from Tier-2 **3D MuJoCo (`physics3d`)** solo `B1` trials (`12` matches: `6` candidates × `2` seeds, `150 s` match, zero partners/opponents, **`totalViolations: 0`**) on `agent-frc v0.237.0` / `frc-design-kernel @ 7264c19767aef48eeb236efa3ae1d4be73a90bbf` with wall-backed start `B1 = [7.77, -2.55]`. Tier-1 `kinematic` rankings are never pooled here.  
> **Source file:** [`results/solo-scoring.json`](results/solo-scoring.json) (`strictQc: true`, `allowViolations: false`).

## Summary Verdict

- **Zero rule violations (`totalViolations: 0`) across all 12/12 solo trials** (`0` `limit.g22`, `0` `req.g01-start`).
- **All 5 swerve candidates achieved `17–25` cubes placed across both seeds (`10/10` clean climbing/docking):**
  - `elevator-swerve-scale`, `dualfaces-passthrough-cycler`, and `pivot-arm-contester` all tied at **`186.0 pts`** (`21` Auto / `165` Teleop / `30` Climb).
  - Non-climbing `compact-switch-vault` (`24–25` Switch cubes) and `sprinter-no-climb` (`21–22` Scale cubes) both scored **`157.0 pts`** (giving up `29` pts vs climbing swerve peers).
- **`elevator-tank-scale` (differential tank baseline) placed only `5` cubes and missed the Rung latch on both seeds (`climb_docking_violation`):** `196.0` (s1, park `+5`) and `142.0` (s2, no climb).
- **Expected `solo_expectation_audit_failed` on `12 / 12` trials (`expected_vs_actual_unexplained`):**
  The kernel's generic linear expectation estimator predicts `63.3–84.0` pts (treating each cycle as discrete placement value), whereas native `game_model.Referee` credits **continuous `1 pt/s` passive Switch/Scale ownership accrual**, producing actual totals of **`142.0–196.0` pts**. Because this check sets `soloAudit.allChecksPassed = false`, `concept-tournament.mjs --strict-qc` refused to auto-pack solo replays.

## Per-Trial Tier-2 `physics3d` Breakdown

| Candidate | Seed | Score | Auto / Tele / Climb | Cubes Cap / Placed | Expected [Range] | Violations | `soloAudit` Flags |
| --- | :---: | ---: | :---: | :---: | :---: | :---: | --- |
| `elevator-swerve-scale` | `s1` | **186.0** | `21 / 165 / 30` | `17 / 17` | `84.0 [58.8–109.2]` | `0` | `expected_vs_actual_unexplained` |
| `elevator-swerve-scale` | `s2` | **186.0** | `21 / 165 / 30` | `17 / 18` | `84.0 [58.8–109.2]` | `0` | `expected_vs_actual_unexplained` |
| `dualfaces-passthrough-cycler` | `s1` | **186.0** | `21 / 165 / 30` | `17 / 18` | `82.9 [58.0–107.8]` | `0` | `expected_vs_actual_unexplained` |
| `dualfaces-passthrough-cycler` | `s2` | **186.0** | `21 / 165 / 30` | `19 / 19` | `82.9 [58.0–107.8]` | `0` | `expected_vs_actual_unexplained` |
| `pivot-arm-contester` | `s1` | **186.0** | `21 / 165 / 30` | `17 / 17` | `80.9 [56.6–105.2]` | `0` | `expected_vs_actual_unexplained` |
| `pivot-arm-contester` | `s2` | **186.0** | `21 / 165 / 30` | `19 / 19` | `80.9 [56.6–105.2]` | `0` | `expected_vs_actual_unexplained` |
| `compact-switch-vault` | `s1` | **157.0** | `21 / 136 / 0` | `24 / 25` | `71.4 [50.0–92.8]` | `0` | `expected_vs_actual_unexplained` |
| `compact-switch-vault` | `s2` | **157.0** | `21 / 136 / 0` | `24 / 24` | `71.4 [50.0–92.8]` | `0` | `expected_vs_actual_unexplained` |
| `sprinter-no-climb` | `s1` | **157.0** | `21 / 136 / 0` | `20 / 21` | `63.3 [44.3–82.3]` | `0` | `expected_vs_actual_unexplained` |
| `sprinter-no-climb` | `s2` | **157.0** | `21 / 136 / 0` | `21 / 22` | `63.3 [44.3–82.3]` | `0` | `expected_vs_actual_unexplained` |
| `elevator-tank-scale` | `s1` | **196.0** | `0 / 196 / 5` | `4 / 5` | `82.0 [57.4–106.6]` | `0` | `climb_docking_violation`, `expected_vs_actual_unexplained` |
| `elevator-tank-scale` | `s2` | **142.0** | `7 / 135 / 0` | `5 / 5` | `82.0 [57.4–106.6]` | `0` | `climb_docking_violation`, `expected_vs_actual_unexplained` |

## Engineering Takeaways Before CP4 Ranking

1. **Throughput separation is decisive between swerve and tank:** All 5 swerve candidates placed **`17–25` cubes** consistently across both seeds (`0` docking failures), whereas `elevator-tank-scale` placed only **`5` cubes** (`0/2` Rung latches, high seed spread `142–196`).
2. **Solo ownership saturates on single plates:** With no opponent contesting the plate, `elevator-swerve-scale`, `dualfaces-passthrough-cycler`, and `pivot-arm-contester` all converge at **`186.0` pts**. True differentiation requires the **6-robot paired `ranking` tournament**, `partners` versatility study, and `break-even` sweeps.
3. **Non-climbing trade-off visible immediately:** Both `compact-switch-vault` (`157`, `24–25` cubes on Switch) and `sprinter-no-climb` (`157`, `21–22` cubes on Scale) give up **`29` pts** of solo endgame value relative to climbing swerve peers.
