# 2018 FIRST POWER UP robot project (proof of concept)

Conceptual design complete for a 2018 **FIRST POWER UP** robot on season `2018` (`QUALIFICATION` matches; Kickoff storyboard checkpoints **`CP1–CP4` approved**, `actor: students / "2018 Design Pod"`, verified on `agent-frc v0.235.0` and `frc-design-kernel @ a699226350fba90b66a172639b793497039a79f5`). The pod selected **`elevator-swerve-scale`** ([`kickoff/concept-selection.json`](kickoff/concept-selection.json), `7` locked premises under [`kickoff/premises/`](kickoff/premises/)) and emitted a clean handoff contract at [`kickoff/handoffs/elevator-swerve-scale.concept-handoff.json`](kickoff/handoffs/elevator-swerve-scale.concept-handoff.json). **Preliminary Design has not been started** — this PoC stops cleanly at the Conceptual Design boundary. All historical priors are strictly pre-2018 (`--before 2018`, `maxSeasonSeen: 2017`, blind-sealed in [`kickoff/blind-seal.json`](kickoff/blind-seal.json)).

## Summary

- **Selected Concept (`CP4` approved):** **`elevator-swerve-scale`** ([`kickoff/concepts/elevator-swerve-scale.json`](kickoff/concepts/elevator-swerve-scale.json), [`kickoff/concept-selection.json`](kickoff/concept-selection.json)) — `28 × 28 in` `rear-chamfer` four-module swerve (`4.30 m/s`), `48.0 in` (`1.219 m`) stowed / `96.5 in` (`2.451 m`) extended linear elevator (`0.20–2.35 m` release, `1.80 m/s` lift), roller-contact intake (`0.50 s/cube`), and `2.20 m` / `3.2 s` winch climb on the `2.134 m` Rung (`44.0–51.5 kg`).
- **Role (`CP3a`):** `scale-switch-cycler` (fallback: `scale-rung-climber`), anchored by `scale-dominance` finishing `#1` at `Nash 100%` across `driver=rookie` (`+70.8`), `veteran` (`+98.0`), and `elite` (`+121.4`) in 135 Tier-1 `kinematic` 3v3 matches ([`kickoff/strategy.md`](kickoff/strategy.md), [`kickoff/meta-matrix.md`](kickoff/meta-matrix.md)).
- **Candidates (`CP3b`, `concept:check` `6/6` feasible):** [`elevator-swerve-scale`](kickoff/concepts/elevator-swerve-scale.json), [`elevator-tank-scale`](kickoff/concepts/elevator-tank-scale.json) *(differential baseline control)*, [`dualfaces-passthrough-cycler`](kickoff/concepts/dualfaces-passthrough-cycler.json), [`compact-switch-vault`](kickoff/concepts/compact-switch-vault.json), [`pivot-arm-contester`](kickoff/concepts/pivot-arm-contester.json), and [`sprinter-no-climb`](kickoff/concepts/sprinter-no-climb.json) ([`kickoff/conops.md`](kickoff/conops.md), [`kickoff/morphological-coverage.json`](kickoff/morphological-coverage.json)).
- **Solo 3D Foundation (`physics3d --strict-qc`, `12` matches):** `11/12` passed `matchQc` (`10/10` across all 5 swerve candidates, `18–25` cubes placed, `elevator-swerve-scale` **`192.0`**, `dualfaces-passthrough-cycler` **`192.0`**, `pivot-arm-contester` **`190.0`**, `compact-switch-vault` **`164.0`**, `sprinter-no-climb` **`163.0`**). Differential `elevator-tank-scale` placed only `4–5` cubes and missed the Rung latch on both seeds (`climb_docking_violation`; `s1` stall/oscillation). All 12 trials report the expected `expected_vs_actual_unexplained` audit note because native `Referee` credits continuous `1 pt/s` ownership accrual (`163–201` vs linear heuristic `63–84`; [`kickoff/solo-evaluation.md`](kickoff/solo-evaluation.md)).
- **Comparative Tier-1 `kinematic` Studies (strictly separated from `physics3d`):**
  - **[`ranking`](kickoff/results/ranking.json)** (`96` matches, `4` contexts × `4` seeds, `pareto-co-leaders`): **`elevator-swerve-scale` `#1` (`+68.88`, `worstMargin: +17.50`, `2.875` RP — only candidate positive in all 4 contexts)**; `sprinter-no-climb` `#2` co-leader (`+50.38`, `pairedGap: 18.5 ± 13.5`, `leaderSeparatedFromRunnerUp: false`); `elevator-tank-scale` `#5` (`+9.25`, `59.6 ± 17.1` behind swerve); `compact-switch-vault` `#6` (`+7.94`, `pareto: true`). Note `576` zero-point `req.g01-start` pre-match markers (`t = 0 s`, `points: 0`).
  - **[`partners`](kickoff/results/partners.json)** (`48` matches, `4` partner sets × `2` seeds): **`elevator-swerve-scale` `#1` (`+14.25`)**; non-climbing `sprinter-no-climb` collapses to **`#5` (`-47.62`, `61.9 ± 17.3` behind)** when partners cannot climb.
  - **[`break-even`](kickoff/results/break-even.json)** (`72` matches): **`elevator-swerve-scale` `#1`** with competitive bounds `drive.topSpeed >= 12.8 ft/s (3.90 m/s)`, `liftRate >= 1.4 m/s`, and `climbTime` flat `2.0–7.2 s`.
  - **[`scale-vs-vault`](kickoff/results/scale-vs-vault.json)** (`24` matches): **`elevator-swerve-scale` `#1`**; Scale-led priority (`-4.0`) beats Switch+Vault-led priority (`-87.5`) by **`+83.5` pts/match**.
- **Selection & Handoff ([`kickoff/conceptual-design.md`](kickoff/conceptual-design.md)):** `elevator-swerve-scale` locked via `concept:select` with `handoffId: ch-elevator-swerve-scale-89d05bcba1` (`7` premises under [`kickoff/premises/`](kickoff/premises/)).

## Showcase & Workflow

- **Interactive Hub:** [`docs/index.html`](docs/index.html) (`Concept: SELECTED`, `Preliminary: Not Started`)
- **Pit Control Deck Showcase (`CP1–CP4`):** [`docs/concept/index.html`](docs/concept/index.html) — `29` packed replays in `docs/concept/replays/manifest.json` (`18` CP1 sketch rough cuts, `3` CP2 `cp2-combo-*` `physics3d`, `3` CP3a `cp3a-*` `physics3d`, `5` CP4 `rank-*` consequential `physics3d` replays) plus `5` interactive study HTML pages under `docs/concept/studies/`.
- **Workflow Index:** [`docs/workflow.md`](docs/workflow.md)
- **Blind Seal:** [`kickoff/blind-seal.json`](kickoff/blind-seal.json) (`season: 2018`, `compendiumCutoffBefore: 2018`, `cutoffMode: "exclusive-before"`).

## Regenerating inputs and tables

```sh
python scripts/write_concepts_2018.py
python scripts/write_studies_2018.py
python scripts/study_table.py kickoff/results/ranking.json kickoff/results/partners.json kickoff/results/break-even.json kickoff/results/scale-vs-vault.json
```
