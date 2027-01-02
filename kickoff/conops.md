# 2018 FIRST POWER UP Concept of Operations (ConOps — CP3b)

> **Blind-history cutoff:** Strictly pre-2018 compendium priors (`--before 2018`, `maxSeasonSeen: 2017`). Zero 2018+ team numbers, robot names, or championship references.  
> **Selected CP3a role:** `scale-switch-cycler` (fallback: `scale-rung-climber`), anchored by `scale-dominance` finishing #1 across `driver=rookie`, `veteran`, and `elite` (`Nash 100%`).  
> **Frame convention:** All 6 candidates use two rear plan-view chamfers (`frameProfile: { kind: "rear-chamfer", shortSideFractions: [0.1, 0.1] }`) within the `120 in` (`3.048 m`) perimeter and `55 in` (`1.397 m`) starting height limits.

## Match Operating Loop (150 s)

1. **AUTO (0–15 s):** Start backed against `thing.alliance-wall` (`x = ±7.77 m`, strictly outside `zone.exchange-zone`) with 1 preloaded `POWER CUBE`. Cross the `x = ±5.182 m` auto-line (`ach.auto-run`, +5 pts/robot), deliver the preload to `thing.scale-plate` (~1.90 m) or alliance `thing.switch-plate` (~0.61 m), and acquire a nearby cube from `zone.power-cube-zone` / staging line if time permits.
2. **TELEOP (15–120 s):** Repeat single-cube acquire–travel–place cycles (1-cube possession limit) prioritizing:
   - **High-leverage balance plates:** contest `thing.scale-plate` (neutral, 1 pt/s + 2 pt establish in Auto / 1 pt in Teleop) and own `thing.switch-plate`, with opportunistic placement onto opposing `thing.switch-plate` to disrupt red Switch seconds.
   - **Power Up banking (`thing.exchange` → `thing.vault`):** feed cubes through the lower Exchange opening (`0.25 m`) into the Vault columns to reach `LEVITATE` (30 pts, 1 robot cap), `BOOST` (double ownership pts for 10 s), and `FORCE` (override plate ownership for 10 s) when aligned with active ownership.
   - **Stock rotation:** acquire from `zone.power-cube-zone`, `zone.exchange-zone`, `zone.portal`, and midfield staging lines.
3. **ENDGAME (120–150 s):**
   - Climbing candidates (`4/6`) reserve the final `~18 s` to align under `thing.rung` (`2.134 m`), deploy hooks (`reachHeight: 2.20 m`), and winch clear of the Platform (`ach.climbing`, +30 pts).
   - Non-climbing candidates (`2/6`: `compact-switch-vault`, `sprinter-no-climb`) either keep cycling into the final seconds or rest on `thing.platform` (`ach.parking`, +5 pts), relying on `LEVITATE` or climbing alliance partners under the 3-credit endgame cap.

## Candidate Pool Trade-Offs (CP3b — Bets On / Gives Up)

| Candidate ID | Architecture | Bets On | Gives Up |
| --- | --- | --- | --- |
| **`elevator-swerve-scale`** | Swerve, front linear elevator (`2.35 m`, `1.80 m/s`), `3.2 s` Rung climb, `4.30 m/s` | Balanced omnidirectional agility around Switch/Scale/Exchange, proven two-stage linear carriage packaging, full Scale + Rung reach (+25 pts over park), and `scale-dominance` alignment. | Higher drivetrain complexity/cost than differential tank; single-face scoring requires turning to align front face on midfield-to-Scale transitions. |
| **`elevator-tank-scale`** *(baseline control)* | Differential (tank), front linear elevator (`2.35 m`, `1.80 m/s`), `3.0 s` Rung climb, `4.11 m/s` | Lowest drivetrain complexity, robust pushing traction, and matched Scale + Rung envelope to test whether swerve's maneuverability pays for itself on 2018 lanes. | Non-holonomic alignment lag around Switch fences, Scale base, and Exchange openings; wider turning arcs cost cycle time in crowded midfield traffic. |
| **`dualfaces-passthrough-cycler`** | Swerve, dual-face (`front`/`back`) pass-through elevator (`2.38 m`, `1.90 m/s`), `3.6 s` climb, `4.24 m/s` | Eliminating 180° turns between cube pickup and Scale/Switch placement, shaving release latency (`0.35 s`) and improving cycle rhythm in tight null-territory traffic. | Extra carriage/wrist mass (`45.8–53.1 kg`), higher stowed height (`1.26 m`), slight drop in placement reliability (`0.94`), and slower climb (`3.6 s`). |
| **`compact-switch-vault`** | Low-CG swerve (`0.62 m` stowed), low-reach (`0.98 m`), no climb (Platform park), `4.60 m/s` | Minimal CG/mass (`39.9–46.5 kg`), fastest Switch + Exchange/Vault Power Up turnover (`0.42 s` in / `0.32 s` out), low tip risk, and simple single-stage build. | Zero Scale reach (cedes `1.90 m` neutral plate) and zero physical Rung climb (caps individual endgame at +5 pt park unless assigned the single `LEVITATE` slot). |
| **`pivot-arm-contester`** | Swerve, dual-face pivoting arm (`2.32 m`, `0.38 m` standoff reach), `3.4 s` climb, `4.21 m/s` | Longer horizontal standoff (`0.08–0.36 m`) and forgiving heading tolerance (`22°`) when contesting crowded Scale plates, plus rear-arc release flexibility. | Higher dynamic CG and moment arm under load (`0.93` reliability, `4.0 m/s²` accel cap), slower effective vertical lift (`1.65 m/s`), and wider side sweep envelope. |
| **`sprinter-no-climb`** | Ultra-light swerve (`40.8–47.4 kg`), fast elevator (`2.30 m`, `2.10 m/s`), no climb, `4.75 m/s` | Maximum full-match cycle throughput (`4.75 m/s`, `0.40 s` in / `0.30 s` out) and `~18 s` extra late-match cycling by offloading the 3-credit endgame cap to `LEVITATE` + two climbing partners. | Cannot independently contribute a 30 pt physical climb when paired with non-climbing partners or when `LEVITATE` is already spent/unfunded. |

## Morphological Coverage Summary (`kickoff/morphological-coverage.json`)

- **Clearance:** `1` low (`compact-switch-vault`, `0.620 m`), `5` tall (`1.143–1.257 m`).
- **Scoring faces:** `4` single-face (`front`), `2` multi-face (`front` + `back`: `dualfaces-passthrough-cycler`, `pivot-arm-contester`).
- **Endgame:** `4` climb (`2.20 m` reach), `2` no-climb (`compact-switch-vault`, `sprinter-no-climb`).
- **Drive type:** `5` swerve, `1` differential tank baseline (`elevator-tank-scale`).
- **Historical check (`--before 2018`):** `status: "review"`, `exampleCount: 5`, `maxSeasonSeen: 2017` (strictly pre-2018).
