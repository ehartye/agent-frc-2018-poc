# 2018 FIRST POWER UP Strategy & Meta Synthesis (CP1–CP3a)

> **Blind-history cutoff:** All external mechanism priors in this study use the exclusive pre-2018 cutoff (`--before 2018`, `maxSeasonSeen: 2017`, zero 2018+ team, robot, or championship references).  
> **Runtime:** `agent-frc v0.235.0` pinned to `frc-design-kernel @ a699226350fba90b66a172639b793497039a79f5` (Python `3.14.10`, native `game_model.Referee` scoring across Auto-Run, Switch, Scale, Vault/Power-Ups, Park, and Rung Climb).

## 1. CP1 Scope & Conservation Grounding

Nine core 2018 scoring circuits are scoped `analyze` in [`motion-scope.json`](motion-scope.json) (`actor: students / "2018 Design Pod"`): Switch ownership, Scale ownership, Vault Power Cube delivery (Alliance Station and Portal supply loops), Exchange lower-opening banking, `LEVITATE` Power Up, `AUTO-RUN` crossing, Platform `PARKING`, and 2.13 m Rung `CLIMBING`. Eight duplicate ownership sub-rows and the non-drivable `zone.exchange-tunnel` opening are excluded.

All three whiteboard proposals pass native conservation checks under `v0.235.0` (`vault-and-climb`: `PASS` 150–95 / 13% clock; `auto-quest-face-boss`: `TIGHT` 132–105, 4 RP BLUE / 1 RP RED / 7% clock; `scale-switch-vs-vault-climb`: `PASS` 380–200 / 13% clock).

## 2. CP2 Capability Curves & Multi-Fidelity Findings

Tier-1 `kinematic` sweeps (`n=3` seeds) and Tier-2 `physics3d` confirmation spot-checks (`n=1` seed) are kept strictly separate and never pooled:

| Parameter Axis | Tier-1 `kinematic` (`n=3` seeds) | Tier-2 `physics3d` (`n=1` spot-check) | Engineering Takeaway |
| --- | --- | --- | --- |
| `drive.type` (matched `3.9 m/s`) | `swerve` **337.0 ± 12.1** vs `differential` **258.3 ± 42.6** (+78.7 pts) | `swerve` **366.0** vs `differential` **315.0** (+51.0 pts) | Strong omnidirectional advantage around Switch/Scale/Exchange. |
| `releaseHeight.max` (Switch vs Scale) | `0.75–1.65 m`: **283.0 ± 14.4**; `2.00–2.35 m`: **307.3 ± 21.9** (+24.3 pts) | `0.95 m`: **300.0** vs `2.35 m`: **328.0** (+28.0 pts) | Step-jump directly at the `1.902 m` Scale plate lip; flat above `2.00 m`. |
| `endgame.reachHeight` (Park vs Rung) | `0.50 m`: **279.0 ± 20.7** vs `2.20 m`: **307.3 ± 21.9** (+28.3 pts) | `0.50 m`: **255.0** vs `2.20 m`: **328.0** (+73.0 pts) | `2.13 m` Rung climb unlocks the full +25 pt climb-over-park delta. |
| `endgame.climbTime` | Flat **307.3** across `1.8–4.0 s`; tapers at `5.5 s` (305.7) and `7.2 s` (295.7) | — | Target `<= 4.0 s` winch climb (pre-2018 median `3.32 s`). |
| `drive.topSpeed`, `liftRate`, `intake`/`release` | Non-monotone within 3v3 tug-of-war variance (travel dominates active time) | — | Keep `3.8–4.4 m/s`, `1.4–1.8 m/s` lift; do not over-spend on sub-`0.35 s` release. |

*Statistical note:* On `kickoff/motion-narratives.json`, Kneedle classifies `intake-cadence` as `resolved` (knee `1.05 s`) and the remaining 3v3 Tier-1 curves as `flat_within_noise` because seed-to-seed SE overlaps the mean delta.

### Solo Baseline QC (`scale-switch-cycler`, `B1`)

Both `kinematic` and `physics3d` solo baselines complete **7/7 lifecycle stages `[OK]`** and score **`BLUE = 192.0`** natively (`ach.auto-run: 1`, `ach.climbing: 1`, `ach.scale-ownership-est: 1`, `ach.scale-ownership-sec: 145`, `award.climbing` on `thing.rung blue 1` at `140.3 s` / `141.7 s`). The sole `matchQc` flag (`solo_expectation_audit_failed`) is expected: the kernel's discrete linear expectation estimates `83.9 [58.7–109.1]`, whereas native `game_model.Referee` credits continuous passive Scale ownership seconds.

### Tier-2 `physics3d` Whole-Match Schedule Comparison (`cp2-combo-*`)

| Replay Run ID | Schedule Priorities (Scale / Switch / Exch / OppSw) | BLUE pts (RP) | RED pts (RP) | Key Outcome |
| --- | --- | ---: | ---: | --- |
| `cp2-combo-balanced` | `4.0 / 3.0 / 2.5 / 1.2` | **328.0** (1 RP) | 359.0 (2 RP) | 31 placements, 118 s Scale, 247 s Switch, 13 Vault cubes, 2 climbs. |
| `cp2-combo-scale-focus` | `6.0 / 2.5 / 1.5 / 1.0` | **328.0** (1 RP) | 359.0 (2 RP) | Matches balanced trajectory because Scale already led priority order. |
| `cp2-combo-switch-vault` | `1.0 / 4.5 / 5.0 / 1.5` | **301.0** (1 RP) | **401.0** (2 RP) | Abandoning Scale ceded 145 s Scale control to RED (-27 BLUE / +42 RED). |

### Pre-2018 Compendium Priors & Archetype Search (`--before 2018`)

- `pre2018-compendium-priors.json` (`maxSeasonSeen: 2017`, seasons `2014–2017`, 65 rows, grades `C:34 / D:18 / E:13`, zero A/B): roller-contact intake (`0.4–1.7 s`), guided elevator (`0.46–1.7 s` lift, rigging unverified), box release (`0.3–0.7 s`), winch climb (`1.67–7.6 s`, median `3.32 s`), drivetrain speed (`1.83–5.97 m/s`, median `3.66 m/s`).
- `archetype-search.mjs --before 2018`: `status: review`, 5 families / 96 matching robots, `exactShapeMatches: 0` (`shapeFallbackUsed: true` — no pre-2018 `0.33 m` fabric-cube records; only rigid `683×429×307 mm` boxes from 2015). All 5 proposals report `insufficient_historical_metrics`.

## 3. Approved CP2 Archetypes (`archetype-approval.json`)

Five contrasting, `concept-check` passing archetypes (`5/5 valid & feasible`) are approved:
1. **`scale-switch-cycler`** — Swerve high-reach guided-elevator cycler (`2.35 m` release, `1.8 m/s` lift, `3.2 s` Rung climb).
2. **`switch-vault-banker`** — Low-CG swerve sprinter (`0.95 m` max release, `4.6 m/s`) cycling Switch + Exchange/Vault; Platform park.
3. **`vault-specialist`** — Low-profile Exchange feeder (`0.70 m` max release, `0.30 s` release) rushing `FORCE`/`BOOST`/`LEVITATE`; Platform park.
4. **`scale-rung-climber`** — Differential-drive tall-elevator climber (`2.35 m` release, `1.5 m/s` lift, `2.8 s` climb) testing tank drivetrain trade-offs.
5. **`switch-denier`** — Heavy low-CG differential defender disrupting opposing Switch/Exchange lanes; Platform park.

## 4. CP3a 6-Robot Meta Discovery & Role Selection

`meta-discover.mjs` ran **135 Tier-1 `kinematic` 3v3 matches** (`5×5` round-robin × `2` seeds × `3` driver pressures: `rookie`, `veteran`, `elite`) plus **3 packed Tier-2 `physics3d` featured replays** (`cp3a-driver-rookie-*`, `cp3a-driver-veteran-*`, `cp3a-driver-elite-*`). See full matrices in [`meta-matrix.md`](meta-matrix.md).

| Alliance Composition | `driver=rookie` | `driver=veteran` | `driver=elite` |
| --- | --- | --- | --- |
| **`scale-dominance`** (2× `scale-switch-cycler` + 1× `scale-rung-climber`) | **7-1-0, +70.8 ± 11.9, Nash 100%** | **8-0-0, +98.0 ± 6.0, Nash 100% (`meta-staple`)** | **8-0-0, +121.4 ± 10.9, Nash 100% (`meta-staple`)** |
| `scale-switch-core` | 5-3-0, +31.9 ± 13.4 | 5-3-0, +55.6 ± 20.1 | 4-4-0, -4.9 ± 9.3 |
| `vault-switch-rush` | 1-7-0, -19.1 ± 10.9 | 3-5-0, -18.7 ± 16.5 | 3-5-0, -25.2 ± 11.5 |
| `differential-value` | 6-2-0, +1.9 ± 15.8 | 3-5-0, -42.4 ± 37.2 | 5-3-0, -9.8 ± 13.2 |
| `defense-disruptor` | 1-7-0, -85.5 ± 19.9 | 1-7-0, -92.5 ± 32.8 | 0-8-0, -81.4 ± 9.9 |

*Coverage note:* 14/15 alliance slots match approved CP2 archetypes directly; `differential-value` slot 3 pairs `switch-denier` with `cycler-park` instead of `zone-denier` (recorded honestly in `meta-matrix.json`).

**Selected Role (`role-selection.json`):** **`scale-switch-cycler`** (fallback: **`scale-rung-climber`**).  
Scale ownership dominates every driver tier and scales monotonically with execution quality (`+70.8` rookie → `+98.0` veteran → `+121.4` elite, undefeated `8-0-0` at veteran and elite). Abandoning Scale for Vault rush or full-time defense consistently loses 40–150 pts across all tested ecosystems.

**Exported CP3b/CP4 Ecosystems (`kickoff/ecosystems/`):**
- `emergent-champion-mirror.json`
- `emergent-best-counter.json`
- `quals-rookie-pressure.json`
