# 2018 FIRST POWER UP robot project (proof of concept)

Conceptual design complete for a 2018 **FIRST POWER UP** robot on season `2018` (`QUALIFICATION` matches; Kickoff storyboard checkpoints **`CP1–CP4` approved**, `actor: students / "2018 Design Pod"`, verified on `agent-frc v0.237.0` and `frc-design-kernel @ 7264c19767aef48eeb236efa3ae1d4be73a90bbf`). All 6 robots start backed flush against `thing.alliance-wall` (`x = ±7.77 m`, strictly outside `zone.exchange-zone`), delivering **`0` `limit.g22` fouls and `0` `req.g01-start` violations across all 11 `physics3d` replays and all 252 CP4 study matches**. The pod selected **`elevator-swerve-scale`** ([`kickoff/concept-selection.json`](kickoff/concept-selection.json), `7` locked premises under [`kickoff/premises/`](kickoff/premises/)) and emitted a clean handoff contract at [`kickoff/handoffs/elevator-swerve-scale.concept-handoff.json`](kickoff/handoffs/elevator-swerve-scale.concept-handoff.json). **Preliminary Design has not been started** — this PoC stops cleanly at the Conceptual Design boundary. All historical priors are strictly pre-2018 (`--before 2018`, `maxSeasonSeen: 2017`, blind-sealed in [`kickoff/blind-seal.json`](kickoff/blind-seal.json)).

## Summary

- **Selected Concept (`CP4` approved):** **`elevator-swerve-scale`** ([`kickoff/concepts/elevator-swerve-scale.json`](kickoff/concepts/elevator-swerve-scale.json), [`kickoff/concept-selection.json`](kickoff/concept-selection.json)) — `28 × 28 in` `rear-chamfer` four-module swerve (`4.30 m/s`), `48.0 in` (`1.219 m`) stowed / `96.5 in` (`2.451 m`) extended linear elevator (`0.20–2.35 m` release, `1.80 m/s` lift), roller-contact intake (`0.50 s/cube`), and `2.20 m` / `3.2 s` winch climb on the `2.134 m` Rung (`44.0–51.5 kg`).
- **Role (`CP3a`):** `scale-switch-cycler` (fallback: `scale-rung-climber`), anchored by `scale-dominance` finishing `#1` at `Nash ~100%` across `driver=rookie` (`+79.2`, `7-1-0`), `veteran` (`+70.9`, `7-1-0`), and `elite` (`+81.2`, `8-0-0`) in 135 Tier-1 `kinematic` 3v3 matches ([`kickoff/strategy.md`](kickoff/strategy.md), [`kickoff/meta-matrix.md`](kickoff/meta-matrix.md)).
- **CP2 Distinct 3D Combo Schedules (`physics3d`, `0` violations each):**
  - `cp2-combo-balanced`: `298–331` pts (Scale `33`, Switch `165`, Vault `25`, `1` climb, `12.1°` peak pitch)
  - `cp2-combo-scale-focus`: **`405–262` pts** (triple Scale-capable fleet: Scale `151`, Switch `134`, Vault `45`, `1` climb, `20.7°` peak pitch)
  - `cp2-combo-switch-vault`: `299–419` pts (Scale `10`, Switch `169`, Vault `45`, `1` climb, `13.3°` peak pitch)
- **Candidates (`CP3b`, `concept:check` `6/6` feasible):** [`elevator-swerve-scale`](kickoff/concepts/elevator-swerve-scale.json), [`elevator-tank-scale`](kickoff/concepts/elevator-tank-scale.json) *(differential baseline control)*, [`dualfaces-passthrough-cycler`](kickoff/concepts/dualfaces-passthrough-cycler.json), [`compact-switch-vault`](kickoff/concepts/compact-switch-vault.json), [`pivot-arm-contester`](kickoff/concepts/pivot-arm-contester.json), and [`sprinter-no-climb`](kickoff/concepts/sprinter-no-climb.json) ([`kickoff/conops.md`](kickoff/conops.md), [`kickoff/morphological-coverage.json`](kickoff/morphological-coverage.json)).
- **Solo 3D Foundation (`physics3d --strict-qc`, `12` matches, `totalViolations: 0`):** All 5 swerve candidates achieved `17–25` cubes placed with zero rule violations (`elevator-swerve-scale` **`186.0`**, `dualfaces-passthrough-cycler` **`186.0`**, `pivot-arm-contester` **`186.0`**, `compact-switch-vault` **`157.0`**, `sprinter-no-climb` **`157.0`**). Differential `elevator-tank-scale` placed only `5` cubes and missed the Rung latch on both seeds (`climb_docking_violation`). All 12 trials report the expected `expected_vs_actual_unexplained` audit note because native `Referee` credits continuous `1 pt/s` ownership accrual (`142–196` vs linear heuristic `63–84`; [`kickoff/solo-evaluation.md`](kickoff/solo-evaluation.md)).
- **Comparative Tier-1 `kinematic` Studies (`totalViolations: 0` across all 240 matches; strictly separated from `physics3d`):**
  - **[`ranking`](kickoff/results/ranking.json)** (`96` matches, `4` contexts × `4` seeds, `pareto-co-leaders`): **`elevator-swerve-scale` `#1` (`+104.06`, `worstMargin: +85.75`, `3.000` RP, `maximumRegret: 32`)**; `sprinter-no-climb` `#2` co-leader (`+95.25`, `pairedGap: 8.81 ± 17.96`, `leaderSeparatedFromRunnerUp: false`); `pivot-arm-contester` `#3` (`+90.88`); `compact-switch-vault` `#4` (`+88.38`, `pareto: true`); `elevator-tank-scale` `#5` (`+60.06`, `44.0 ± 20.4` behind swerve); `dualfaces-passthrough-cycler` `#6` (`+58.12`).
  - **[`partners`](kickoff/results/partners.json)** (`48` matches, `4` partner sets × `2` seeds): `dualfaces-passthrough-cycler` `#1` (`+13.62`), `elevator-tank-scale` `#2` (`+7.88`), **`elevator-swerve-scale` `#3` (`+7.25`)**; non-climbing `sprinter-no-climb` drops to `#4` (`-16.75`) and `compact-switch-vault` to `#6` (`-58.50`).
  - **[`break-even`](kickoff/results/break-even.json)** (`72` matches): `dualfaces-passthrough-cycler` leads at `+53.0`; `elevator-swerve-scale` is `+40.0` at base (`+82.5` at `11.0 ft/s` lower-speed sweep point).
  - **[`scale-vs-vault`](kickoff/results/scale-vs-vault.json)** (`24` matches): Scale-led priority outperforms Switch+Vault-led priority by **`+118.5` pts/match** for `elevator-swerve-scale` (`+40.0` vs `-78.5`).
- **Selection & Handoff ([`kickoff/conceptual-design.md`](kickoff/conceptual-design.md)):** `elevator-swerve-scale` locked via `concept:select` with `handoffId: ch-elevator-swerve-scale-ef2de9126e` (`7` premises under [`kickoff/premises/`](kickoff/premises/)).

## Showcase & Workflow

- **Interactive Hub:** [`docs/index.html`](docs/index.html) (`Concept: SELECTED`, `Preliminary: Not Started`)
- **Pit Control Deck Showcase (`CP1–CP4`):** [`docs/concept/index.html`](docs/concept/index.html) — `29` packed replays in `docs/concept/replays/manifest.json` (`18` CP1 sketch rough cuts, `3` CP2 `cp2-combo-*` `physics3d`, `3` CP3a `cp3a-*` `physics3d`, `5` CP4 `rank-*` consequential `physics3d` replays; **`0` `limit.g22` fouls, `0` `req.g01-start` violations across all 11 `physics3d` runs**) plus `5` interactive study HTML pages under `docs/concept/studies/` and staged 2018 3D field GLB (`viewer-field.glb.gz`).
- **Workflow Index:** [`docs/workflow.md`](docs/workflow.md)
- **Blind Seal:** [`kickoff/blind-seal.json`](kickoff/blind-seal.json) (`season: 2018`, `compendiumCutoffBefore: 2018`, `cutoffMode: "exclusive-before"`).

## Regenerating inputs and tables

```sh
python scripts/write_concepts_2018.py
python scripts/write_studies_2018.py
python scripts/study_table.py kickoff/results/ranking.json kickoff/results/partners.json kickoff/results/break-even.json kickoff/results/scale-vs-vault.json
```
