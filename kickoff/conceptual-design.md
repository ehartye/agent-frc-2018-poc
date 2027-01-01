# 2018 FIRST POWER UP Conceptual Design Summary (CP1–CP4)

> **Status:** Conceptual Design complete (**`CP1–CP4` approved**, `actor: students / "2018 Design Pod"`). Clean handoff emitted at [`handoffs/elevator-swerve-scale.concept-handoff.json`](handoffs/elevator-swerve-scale.concept-handoff.json) (`handoffId: ch-elevator-swerve-scale-89d05bcba1`). No preliminary CAD release has been started (`Preliminary: Not Started`).  
> **Runtime:** `agent-frc v0.235.0` pinned to `frc-design-kernel @ a699226350fba90b66a172639b793497039a79f5` (Python `3.14.10`, native `game_model.Referee` scoring).  
> **Blind-history cutoff:** Exclusive `--before 2018` (`maxSeasonSeen: 2017`, zero 2018+ team, robot, or championship references).

## 1. Selected Concept (`CP4`)

- **Selected candidate:** **`elevator-swerve-scale`** — *Linear-Elevator Swerve Scale + Rung Climber* ([`concepts/elevator-swerve-scale.json`](concepts/elevator-swerve-scale.json), [`concept-selection.json`](concept-selection.json)).
- **Architecture:** Four-module swerve (`4.30 m/s` / `14.1 ft/s`, `4.3 m/s²`, `295 deg/s`), `28 × 28 in` (`0.711 × 0.711 m`) `rear-chamfer` frame (`0.080 m` bumpers), `48.0 in` (`1.219 m`) stowed height, `96.5 in` (`2.451 m`) extended height, front roller-contact intake (`0.50 m` wide, `0.50 s/cube`), single-stage/two-stage linear elevator (`0.20–2.35 m` release, `1.80 m/s` lift, `0.40 s` release, `0.96` reliability), and `2.20 m` reach / `3.2 s` winch climb on the `2.134 m` Rung (`44.0–51.5 kg` / `97.0–113.5 lb`).
- **Locked design premises (`7` files in [`premises/`](premises/)):** frame length, frame width, stowed height, max height, max reach, `power-cube` storage capacity (`1`), and mass envelope.
- **Statistical status:** **`pareto-co-leaders`** (`leaderSeparatedFromRunnerUp: false` on [`results/ranking.json`](results/ranking.json)). Runner-up **`sprinter-no-climb`** finishes `+50.38` (`pairedGapFromLeader: 18.5 ± 13.5`, `statisticallyTiedWithLeader: true`), while **`compact-switch-vault`** also sits on the Pareto frontier (`pareto: true`) for minimal mass/complexity. **`elevator-swerve-scale`** is selected over `sprinter-no-climb` because it is the **only candidate positive in all 4 ranking contexts** (`worstMargin: +17.50` vs `-51.25`), posts the lowest `maximumRegret` (`16.5` vs `68.75`), and **holds `#1` (`+14.25`) in `partners` where non-climbing `sprinter-no-climb` collapses to `#5` (`-47.62`)** when partners cannot climb.

## 2. Candidate Pool (`CP3b` — `6/6` `concept-check` Feasible)

All six candidates under [`concepts/`](concepts/) follow the `rear-chamfer` frame convention, pass `concept-check.mjs` (`6/6` valid & feasible, `0` rule errors; receipts in [`checks/`](checks/)), and cover the 2018 morphological space ([`morphological-coverage.json`](morphological-coverage.json), `complete: true`, `--before 2018`). Full trade-offs live in [`conops.md`](conops.md).

## 3. Tier-2 `physics3d` Solo Evaluation (`solo-scoring`)

See [`solo-evaluation.md`](solo-evaluation.md) and [`results/solo-scoring.json`](results/solo-scoring.json) (`12` solo `B1` matches, kept strictly separate from Tier-1 `kinematic` tables):
- All 5 swerve candidates passed **`10/10` `matchQc`** (`0` pathing, oscillation, stall, or human-player failures), placing `18–25` cubes per match (`elevator-swerve-scale`: `192.0`, `dualfaces-passthrough-cycler`: `192.0`, `pivot-arm-contester`: `190.0`, `compact-switch-vault`: `164.0`, `sprinter-no-climb`: `163.0`).
- **`elevator-tank-scale` (differential tank baseline)** placed only `4–5` cubes, missed the Rung latch on both seeds (`climb_docking_violation`), and failed `matchQc` on `s1` (`robot_loop_without_progress` near `(0.81, 1.00)`, `robot_path_oscillation` near `(5.27, 2.63)`).
- **Honest audit disclosure:** All 12 solo trials flag `expected_vs_actual_unexplained` because the kernel's generic linear expectation estimator predicts `63.3–84.0` pts while native `game_model.Referee` credits continuous `1 pt/s` Switch/Scale ownership accrual (`163.0–201.0` pts).

## 4. Tier-1 `kinematic` Comparative Studies (No Engine Pooling)

### Paired `ranking` Tournament (`96` matches: `4` contexts × `4` seeds, [`results/ranking.json`](results/ranking.json))

| Rank | Candidate | Mean Margin | Worst Margin | CI95 | Mean RP | Gap ± SE | Tied | Pareto | Contexts (Mirror / Counter / Rookie / DefDenier) |
| ---: | --- | ---: | ---: | :---: | ---: | :---: | :---: | :---: | --- |
| 1 | **`elevator-swerve-scale`** | **+68.88** | **+17.50** | `[32.7, 105.1]` | **2.875** | `0.0 ± 0.0` | `True` | `True` | `+17.5 / +68.8 / +27.2 / +162.0` |
| 2 | `sprinter-no-climb` | +50.38 | -51.25 | `[4.6, 96.2]` | 2.625 | `18.5 ± 13.5` | `True` | `True` | `-51.2 / +69.0 / +43.8 / +140.0` |
| 3 | `pivot-arm-contester` | +33.62 | -56.50 | `[-14.3, 81.6]` | 2.375 | `35.2 ± 11.3` | `False` | `False` | `-56.5 / +37.8 / +5.0 / +148.2` |
| 4 | `dualfaces-passthrough-cycler` | +23.12 | -128.75 | `[-31.7, 78.0]` | 2.375 | `45.8 ± 20.2` | `False` | `False` | `-128.8 / +78.5 / +43.0 / +99.8` |
| 5 | `elevator-tank-scale` *(control)* | +9.25 | -79.75 | `[-42.4, 60.9]` | 2.375 | `59.6 ± 17.1` | `False` | `False` | `-79.8 / -23.2 / +24.0 / +116.0` |
| 6 | `compact-switch-vault` | +7.94 | -132.50 | `[-45.1, 61.0]` | 2.250 | `60.9 ± 18.3` | `False` | `True` | `-132.5 / +24.5 / +30.2 / +109.5` |

*Disclosure on `totalViolations`:* All 96 matches record `6` zero-point `req.g01-start` pre-match markers at `t = 0 s` (`96 × 6 = 576`, `points: 0`) because curated `startXY` sits at `x = ±5.45 m` just behind `zone.auto-line` (`±5.182 m`). Match scores are completely unaffected.  
*Replays packed:* `5/6` consequential `physics3d` match replays packed cleanly in `docs/concept/replays/` (`sprinter-no-climb`, `pivot-arm-contester`, `dualfaces-passthrough-cycler`, `elevator-tank-scale`, `compact-switch-vault`). `elevator-swerve-scale` hit transient 6.6–6.9 s traffic stalls on the mirror `physics3d` replay pack retries (`s1–s4`); its `cp2-combo-*` and `cp3a-*` `physics3d` replays are packed and viewable.

### Partner Versatility (`48` matches, [`results/partners.json`](results/partners.json))

| Rank | Candidate | Mean Margin | Mean RP | Weak | Strong | Mixed | Vault-Heavy |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **`elevator-swerve-scale`** | **+14.25** | 1.750 | `-39.0` | **`+126.0`** | `+7.5` | `-37.5` |
| 2 | `pivot-arm-contester` | +4.00 | **2.000** | `-64.5` | `+106.0` | `+8.5` | `-34.0` |
| 3 | `dualfaces-passthrough-cycler` | -7.25 | 1.750 | `-52.5` | `+27.5` | `+29.5` | `-33.5` |
| 4 | `elevator-tank-scale` | -21.88 | 1.750 | `-69.0` | `-9.0` | `+50.0` | `-59.5` |
| 5 | `sprinter-no-climb` | -47.62 | 1.500 | **`-88.5`** | `+26.0` | `-46.5` | **`-81.5`** |
| 6 | `compact-switch-vault` | -53.50 | 1.500 | `-114.5` | `+88.0` | `-88.0` | `-99.5` |

### Break-Even Sweeps (`72` matches, [`results/break-even.json`](results/break-even.json))

- **`elevator-swerve-scale` `#1` (`-4.00`, `2.000` RP)** with clean lower competitive thresholds:
  - `drive.topSpeed`: competitive across **`12.8–15.5 ft/s` (`3.90–4.72 m/s`)**; loses lead at `11.0 ft/s` (`3.35 m/s`).
  - `outputs[0].place.liftRate`: competitive across **`1.4–2.3 m/s`**; loses lead at `1.0 m/s`.
  - `endgame.climbTime`: flat across **`2.0–7.2 s`** (note: CP2 kinematic curve tapers above `5.5 s`, so target `<= 4.0 s`).
- All other 5 candidates stayed non-competitive across their tested one-at-a-time sweeps relative to `elevator-swerve-scale`.

### Scale-Led vs Switch+Vault-Led Priority (`24` matches, [`results/scale-vs-vault.json`](results/scale-vs-vault.json))

- **`elevator-swerve-scale` `#1` (`-45.75`, `1.500` RP):** keeping Scale-led priority (`-4.0`) beats shifting to Switch+Vault-led priority (`-87.5`) by **`+83.5` pts/match** against a Scale-led mirror.
- **`compact-switch-vault` `#6` (`-109.75`):** even under Switch+Vault-led priority, lacking Scale reach trails by `75–80+` pts/match.

## 5. Key Engineering Decisions for Preliminary Design 1.0

1. **Commit to four-module swerve over differential tank:** `+59.6 ± 17.1` pts/match in `ranking` (`+51–79` pts in matched-speed CP2 sweeps) and `2/2` clean Rung latches vs `0/2` for tank in `solo-scoring`.
2. **Preserve full Scale (`>= 2.00 m`) + Rung (`2.20 m`) elevator reach:** Do not trade away the physical Rung climb for weight savings; `sprinter-no-climb` drops 62 pts/match behind when partners cannot climb.
3. **Hold `drive.topSpeed >= 3.90 m/s` (`12.8 ft/s`), `liftRate >= 1.40 m/s`, and `climbTime <= 4.0 s`:** Targets set cleanly above break-even knees and aligned with pre-2018 compendium envelopes.
4. **Next phase boundary:** Begin Preliminary Design 1.0 by consuming [`handoffs/elevator-swerve-scale.concept-handoff.json`](handoffs/elevator-swerve-scale.concept-handoff.json) and the `7` locked premises under [`premises/`](premises/).
