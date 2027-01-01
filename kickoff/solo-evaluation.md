# 2018 FIRST POWER UP Solo 3D Evaluation (`physics3d --strict-qc`)

> **Engine separation:** All results below come exclusively from Tier-2 **3D MuJoCo (`physics3d`)** solo `B1` trials (`12` matches: `6` candidates × `2` seeds, `150 s` match, zero partners/opponents) on `agent-frc v0.235.0` / `frc-design-kernel @ a699226350fba90b66a172639b793497039a79f5`. Tier-1 `kinematic` rankings are never pooled here.  
> **Source file:** [`results/solo-scoring.json`](results/solo-scoring.json) (`strictQc: true`, `allowViolations: false`).

## Summary Verdict

- **11 / 12 trials passed `matchQc` (`0` pathing, oscillation, stall, corridor, or human-player errors)** across all **5 swerve candidates** (`10/10` clean) and `elevator-tank-scale s2`.
- **`elevator-tank-scale` (differential tank baseline) failed `matchQc` on `s1` and `climb_docking_violation` on both seeds:**
  - `s1`: `robot_loop_without_progress` during `drive_to_endgame` (`[139.5, 146.4] s` near `(0.81, 1.00)`, `0.23 m` span) plus `robot_path_oscillation` (`4` clustered uncommanded `>125°` reversals near `(5.27, 2.63)`). Ended parked on the Platform (`+5` pts) instead of latched on the Rung (`+30` pts), with only `3` captures / `4` placements.
  - `s2`: `matchQc.passed = true`, `4` captures / `5` placements, missed the Rung latch window (`0` climb), and scored `201.0` pts purely because an uncontested robot happened to tip both `Scale` (`108 s`) and `Switch` (`86 s`) during Teleop with zero opposition.
- **Expected `solo_expectation_audit_failed` on `12 / 12` trials (`expected_vs_actual_unexplained`):**
  The kernel's generic linear expectation estimator predicts `63.3–84.0` pts (treating each cycle as discrete placement value), whereas native `game_model.Referee` credits **continuous `1 pt/s` passive Switch/Scale ownership accrual** (`135 s` Teleop + `18–22 s` Auto), producing actual totals of **`163.0–201.0` pts**. Because this check sets `soloAudit.allChecksPassed = false`, `concept-tournament.mjs --strict-qc` refused to auto-pack solo replays (`0` packed from `solo-scoring`). Tier-1 `ranking` records this honest `soloFoundation` status without suppressing or fabricating any QC flag.

## Per-Trial Tier-2 `physics3d` Breakdown

| Candidate | Seed | Score | Auto / Tele / Climb | Cubes Cap / Placed | Latch (s) | Expected [Range] | `matchQc` | `soloAudit` Flags |
| --- | :---: | ---: | :---: | :---: | :---: | :---: | :---: | --- |
| `elevator-swerve-scale` | `s1` | **192.0** | `27 / 165 / 30` | `21 / 22` | `138.7` | `84.0 [58.8–109.2]` | **PASS** | `expected_vs_actual_unexplained` |
| `elevator-swerve-scale` | `s2` | **192.0** | `27 / 165 / 30` | `18 / 19` | `140.5` | `84.0 [58.8–109.2]` | **PASS** | `expected_vs_actual_unexplained` |
| `dualfaces-passthrough-cycler` | `s1` | **192.0** | `27 / 165 / 30` | `19 / 20` | `140.3` | `82.9 [58.0–107.8]` | **PASS** | `expected_vs_actual_unexplained` |
| `dualfaces-passthrough-cycler` | `s2` | **192.0** | `27 / 165 / 30` | `18 / 19` | `139.4` | `82.9 [58.0–107.8]` | **PASS** | `expected_vs_actual_unexplained` |
| `pivot-arm-contester` | `s1` | **190.0** | `25 / 165 / 30` | `19 / 20` | `141.6` | `80.9 [56.6–105.2]` | **PASS** | `expected_vs_actual_unexplained` |
| `pivot-arm-contester` | `s2` | **190.0** | `25 / 165 / 30` | `20 / 21` | `138.7` | `80.9 [56.6–105.2]` | **PASS** | `expected_vs_actual_unexplained` |
| `compact-switch-vault` | `s1` | **164.0** | `29 / 135 / 0` | `25 / 25` | `—` | `71.4 [50.0–92.8]` | **PASS** | `expected_vs_actual_unexplained` |
| `compact-switch-vault` | `s2` | **164.0** | `29 / 135 / 0` | `25 / 25` | `—` | `71.4 [50.0–92.8]` | **PASS** | `expected_vs_actual_unexplained` |
| `sprinter-no-climb` | `s1` | **163.0** | `27 / 136 / 0` | `20 / 21` | `—` | `63.3 [44.3–82.3]` | **PASS** | `expected_vs_actual_unexplained` |
| `sprinter-no-climb` | `s2` | **163.0** | `27 / 136 / 0` | `22 / 23` | `—` | `63.3 [44.3–82.3]` | **PASS** | `expected_vs_actual_unexplained` |
| `elevator-tank-scale` | `s1` | **121.0** | `5 / 116 / 5` | `3 / 4` | `—` | `82.0 [57.4–106.6]` | **FAIL** (`loop`, `oscillation`) | `path_smoothness`, `climb_docking`, `expected_vs_actual_unexplained` |
| `elevator-tank-scale` | `s2` | **201.0** | `5 / 196 / 0` | `4 / 5` | `—` | `82.0 [57.4–106.6]` | **PASS** | `climb_docking`, `expected_vs_actual_unexplained` |

## Engineering Takeaways Before CP4 Ranking

1. **Throughput separation is huge between swerve and tank:** All 5 swerve candidates placed **`19–25` cubes** consistently across both seeds (`0` QC failures), whereas `elevator-tank-scale` placed only **`4–5` cubes** (`121–201` pts, unstable auto timing, `0/2` Rung latches).
2. **Solo ownership saturates on single plates:** With no opponent contesting the plate, `elevator-swerve-scale` (`192`), `dualfaces-passthrough-cycler` (`192`), and `pivot-arm-contester` (`190`) all cap near the exact `2018` single-plate maximum (`5` Auto-Run + `2` Auto est + `20` Auto sec + `135` Teleop sec + `30` Climb = `192`). True differentiation requires the **6-robot paired `ranking` tournament**, `partners` versatility study, and `break-even` sweeps.
3. **Non-climbing trade-off visible immediately:** Both `compact-switch-vault` (`164`, `25` cubes on Switch) and `sprinter-no-climb` (`163`, `21–23` cubes on Scale) give up exactly **`~28–30` pts** of solo endgame value relative to climbing swerve peers.
