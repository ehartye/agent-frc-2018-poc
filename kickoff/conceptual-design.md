# 2018 FIRST POWER UP Conceptual Design Summary (CP1–CP4)

> **Status:** Conceptual Design complete (**`CP1–CP4` approved**, `actor: students / "2018 Design Pod"`). Clean handoff emitted at [`handoffs/elevator-swerve-scale.concept-handoff.json`](handoffs/elevator-swerve-scale.concept-handoff.json) (`handoffId: ch-elevator-swerve-scale-ef2de9126e`). No preliminary CAD release has been started (`Preliminary: Not Started`).  
> **Runtime:** `agent-frc v0.237.0` pinned to `frc-design-kernel @ 7264c19767aef48eeb236efa3ae1d4be73a90bbf` (Python `3.14.10`, native `game_model.Referee` scoring, wall-backed `startXY = ±7.77 m` outside `zone.exchange-zone`, MuJoCo sparse-piece clearing enabled).  
> **Blind-history cutoff:** Exclusive `--before 2018` (`maxSeasonSeen: 2017`, zero 2018+ team, robot, or championship references).

## 1. Selected Concept (`CP4`)

- **Selected candidate:** **`elevator-swerve-scale`** — *Linear-Elevator Swerve Scale + Rung Climber* ([`concepts/elevator-swerve-scale.json`](concepts/elevator-swerve-scale.json), [`concept-selection.json`](concept-selection.json)).
- **Architecture:** Four-module swerve (`4.30 m/s` / `14.1 ft/s`, `4.3 m/s²`, `295 deg/s`), `28 × 28 in` (`0.711 × 0.711 m`) `rear-chamfer` frame (`0.080 m` bumpers), `48.0 in` (`1.219 m`) stowed height, `96.5 in` (`2.451 m`) extended height, front roller-contact intake (`0.50 m` wide, `0.50 s/cube`), single-stage/two-stage linear elevator (`0.20–2.35 m` release, `1.80 m/s` lift, `0.40 s` release, `0.96` reliability), and `2.20 m` reach / `3.2 s` winch climb on the `2.134 m` Rung (`44.0–51.5 kg` / `97.0–113.5 lb`).
- **Locked design premises (`7` files in [`premises/`](premises/)):** frame length, frame width, stowed height, max height, max reach, `power-cube` storage capacity (`1`), and mass envelope.
- **Statistical status:** **`pareto-co-leaders`** (`leaderSeparatedFromRunnerUp: false` on [`results/ranking.json`](results/ranking.json)). Runner-up **`sprinter-no-climb`** finishes `+95.25` (`pairedGapFromLeader: 8.81 ± 17.96`, `statisticallyTiedWithLeader: true`), while **`compact-switch-vault`** also sits on the Pareto frontier (`pareto: true`) for minimal mass/complexity. **`elevator-swerve-scale`** is selected for `#1` mean margin (`+104.06`), `#1` worst margin (`+85.75` vs `+51.75`), perfect `3.000` RP across all 16 matches, lowest `maximumRegret` (`32`), tied `#1` solo `physics3d` (`186.0`), and positive partner versatility (`+7.25` vs `-16.75` for non-climbing `sprinter-no-climb`).

## 2. Candidate Pool (`CP3b` — `6/6` `concept-check` Feasible)

All six candidates under [`concepts/`](concepts/) follow the `rear-chamfer` frame convention, pass `concept-check.mjs` (`6/6` valid & feasible, `0` rule errors on kernel `7264c19`; receipts in [`checks/`](checks/)), and cover the 2018 morphological space ([`morphological-coverage.json`](morphological-coverage.json), `complete: true`, `--before 2018`). Full trade-offs live in [`conops.md`](conops.md).

## 3. Tier-2 `physics3d` Solo Evaluation (`solo-scoring`)

See [`solo-evaluation.md`](solo-evaluation.md) and [`results/solo-scoring.json`](results/solo-scoring.json) (`12` solo `B1` matches, **`totalViolations: 0`**, kept strictly separate from Tier-1 `kinematic` tables):
- All 5 swerve candidates achieved `17–25` cubes placed per match with zero rule violations (`elevator-swerve-scale`: `186.0`, `dualfaces-passthrough-cycler`: `186.0`, `pivot-arm-contester`: `186.0`, `compact-switch-vault`: `157.0`, `sprinter-no-climb`: `157.0`).
- **`elevator-tank-scale` (differential tank baseline)** placed only `5` cubes and missed the Rung latch on both seeds (`climb_docking_violation`).
- **Honest audit disclosure:** All 12 solo trials flag `expected_vs_actual_unexplained` because the kernel's generic linear expectation estimator predicts `63.3–84.0` pts while native `game_model.Referee` credits continuous `1 pt/s` Switch/Scale ownership accrual (`142.0–196.0` pts).

## 4. Tier-1 `kinematic` Comparative Studies (`totalViolations: 0`, No Engine Pooling)

### Paired `ranking` Tournament (`96` matches: `4` contexts × `4` seeds, [`results/ranking.json`](results/ranking.json))

| Rank | Candidate | Mean Margin | Worst Margin | CI95 | Mean RP | Gap ± SE | Tied | Pareto | Contexts (Mirror / Counter / Rookie / DefDenier) |
| ---: | --- | ---: | ---: | :---: | ---: | :---: | :---: | :---: | --- |
| 1 | **`elevator-swerve-scale`** | **+104.06** | **+85.75** | `[75.1, 133.0]` | **3.000** | `0.00 ± 0.00` | `True` | `True` | `+85.8 / +106.0 / +118.5 / +106.0` |
| 2 | `sprinter-no-climb` | +95.25 | +51.75 | `[74.1, 116.4]` | **3.000** | `8.81 ± 17.96` | `True` | `True` | `+51.8 / +97.0 / +135.2 / +97.0` |
| 3 | `pivot-arm-contester` | +90.88 | -20.50 | `[45.1, 136.6]` | 2.625 | `13.19 ± 22.30` | `True` | `False` | `-20.5 / +116.8 / +150.5 / +116.8` |
| 4 | `compact-switch-vault` | +88.38 | -1.25 | `[47.3, 129.5]` | 2.750 | `15.69 ± 23.28` | `True` | `True` | `-1.2 / +117.0 / +120.8 / +117.0` |
| 5 | `elevator-tank-scale` *(control)* | +60.06 | -30.00 | `[1.9, 118.2]` | 2.500 | `44.00 ± 20.40` | `False` | `False` | `-30.0 / +73.8 / +122.8 / +73.8` |
| 6 | `dualfaces-passthrough-cycler` | +58.12 | -0.75 | `[16.9, 99.3]` | 2.625 | `45.94 ± 22.02` | `True` | `False` | `-0.8 / +50.8 / +131.8 / +50.8` |

*Zero phantom fouls:* **`0` `limit.g22` fouls, `0` `req.g01-start` violations, and `0` total violations** across all 96 `ranking` matches AND all 11 packed `physics3d` replays in `docs/concept/replays/` (`cp2-combo-*`, `cp3a-*`, `rank-*`).

### Partner Versatility (`48` matches, [`results/partners.json`](results/partners.json))

| Rank | Candidate | Mean Margin | Mean RP | Weak | Strong | Mixed | Vault-Heavy |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `dualfaces-passthrough-cycler` | **+13.62** | 1.750 | `-52.0` | **`+122.0`** | `+22.0` | `-37.5` |
| 2 | `elevator-tank-scale` | +7.88 | **2.250** | **`+7.0`** | `0.0` | `+45.5` | `-21.0` |
| 3 | **`elevator-swerve-scale`** | +7.25 | 1.500 | `-48.5` | `+71.0` | **`+51.0`** | `-44.5` |
| 4 | `sprinter-no-climb` | -16.75 | 1.750 | `-88.0` | `+72.5` | `-45.0` | **`-6.5`** |
| 5 | `pivot-arm-contester` | -24.00 | 1.750 | `-45.0` | `+25.0` | `-21.0` | `-55.0` |
| 6 | `compact-switch-vault` | -58.50 | 1.000 | `-94.5` | `+37.0` | `-100.0` | `-76.5` |

### Break-Even Sweeps (`72` matches, [`results/break-even.json`](results/break-even.json))

- `dualfaces-passthrough-cycler` leads this 1-context sweep (`+53.0`, `3.000` RP); **`elevator-swerve-scale`** holds `+40.0` at its base `14.1 ft/s` (`+82.5` at `11.0 ft/s`, `+3.0` at `12.8 ft/s`, `+37.0` at `15.5 ft/s`).

### Scale-Led vs Switch+Vault-Led Priority (`24` matches, [`results/scale-vs-vault.json`](results/scale-vs-vault.json))

- Scale-led priority decisively dominates Switch+Vault-led priority on every top swerve candidate: **`elevator-swerve-scale`** gains **`+118.5` pts/match** (`+40.0` vs `-78.5`), `dualfaces-passthrough-cycler` `+111.5` (`+53.0` vs `-58.5`), and `sprinter-no-climb` `+115.5` (`+39.0` vs `-76.5`).

## 5. Key Engineering Decisions for Preliminary Design 1.0

1. **Commit to four-module swerve over differential tank:** `+44.0 ± 20.4` pts/match in `ranking` (`+51–79` pts in matched-speed CP2 sweeps), `186.0` vs `142–196` unstable solo, and `2/2` clean Rung latches vs `0/2` for tank in `solo-scoring`.
2. **Preserve full Scale (`>= 2.00 m`) + Rung (`2.20 m`) elevator reach:** Do not trade away the physical Rung climb for weight savings; `sprinter-no-climb` drops 24.0 pts/match behind `elevator-swerve-scale` in `partners` (`-16.75` vs `+7.25`).
3. **Hold `drive.topSpeed >= 3.90 m/s` (`12.8 ft/s`), `liftRate >= 1.40 m/s`, and `climbTime <= 4.0 s`:** Targets set cleanly above break-even knees and aligned with pre-2018 compendium envelopes.
4. **Next phase boundary:** Begin Preliminary Design 1.0 by consuming [`handoffs/elevator-swerve-scale.concept-handoff.json`](handoffs/elevator-swerve-scale.concept-handoff.json) and the `7` locked premises under [`premises/`](premises/).
