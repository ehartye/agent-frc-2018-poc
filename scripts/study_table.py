#!/usr/bin/env python3
"""Print compact Markdown summary tables from one or more concept-results@1 JSON files."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def print_result(path: Path) -> None:
    d = json.loads(path.read_text(encoding="utf-8"))
    study_id = (d.get("study") or {}).get("id") or path.stem
    print(f"\n### `{study_id}` ({d.get('mode')}, {d.get('plannedMatches')} matches)\n")
    print(f"- `leader`: `{d.get('leader')}` (`leaderSeparatedFromRunnerUp`: `{d.get('leaderSeparatedFromRunnerUp')}`)")
    print(f"- `qcPassed`: `{d.get('qcPassed')}`, `totalViolations`: `{d.get('totalViolations')}`\n")
    print("| Rank | Candidate | Mean Margin | Worst Margin | CI95 | Mean RP | Gap ± SE | Tied | Pareto |")
    print("| ---: | --- | ---: | ---: | :---: | ---: | :---: | :---: | :---: |")
    for r in d.get("ranking") or []:
        ci = r.get("marginCI95") or [None, None]
        ci_s = f"[{ci[0]:.1f}, {ci[1]:.1f}]" if ci[0] is not None else "—"
        gap = f"{r.get('pairedGapFromLeader', 0):.1f} ± {r.get('pairedGapSE', 0):.1f}"
        print(
            f"| {r['rank']} | `{r['id']}` | {r['meanMargin']:+.2f} | {r['worstMargin']:+.2f} | "
            f"{ci_s} | {r['meanRp']:.3f} | {gap} | {r.get('statisticallyTiedWithLeader')} | {r.get('pareto')} |"
        )


def main() -> None:
    paths = [Path(p) for p in sys.argv[1:]]
    if not paths:
        paths = sorted(Path("kickoff/results").glob("*.json"))
    for p in paths:
        if p.exists():
            print_result(p)


if __name__ == "__main__":
    main()
