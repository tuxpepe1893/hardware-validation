# Maintaining the [Board standardization Wall of Shame](../WALL_OF_SHAME.md)

Use the board link to check the physical hardware, validation notes and tested firmware. The source links point to the scanned commits. Pick a repair target, check its callers and test both the affected board and another board with the same block. Preserve old DTBs until a release carries the replacement. For shared DT changes, compare sorted compiled trees before and after. Never enable a device solely to clear a checkbox.

## Refresh

Use Python 3.10+, PyYAML, Git, GNU cpp and dtc with annotations (tested with 1.8.1). With public Linux, Aura, Mesa and hardware-validation checkouts in the same parent directory, run from hardware-validation:

```sh
git -C ../linux fetch origin main:refs/remotes/origin/main
git -C ../aura fetch origin main:refs/remotes/origin/main
git -C ../mesa fetch origin aurora-wip:refs/remotes/origin/aurora-wip
python3 tools/board_audit.py --mesa ../mesa --dashboard index.html
```

For separate directories use `--linux PATH --aura PATH --mesa PATH`. Reproduce an audit with the same hardware-validation checkout and the report’s full commit IDs using `--linux-ref SHA --aura-ref SHA --mesa-ref SHA --check`. Omit both Mesa options for the original Linux and Aura baseline. Check mode verifies the checklist and latest counts without writing files. Only use public commits. The scanner reads Git objects directly, ignores working tree edits in the source repositories and disables lazy fetching. Partial checkouts need the source blobs for the paths below. Regenerate the validation pages with `python3 tools/hv render` first if changing the inventory.

## Tracking progress

The [history](../wall_of_shame_history.json) starts on 2026-12-20 with 156 targets across 66 boards. Of these, 135 are outside DT (67 kernel, 68 Aura) and 21 are in DT (20 inconsistencies and one disabled device). The baseline predates Mesa coverage. The Outside DT filter includes Mesa userspace checks when that checkout is supplied.

Each changed audit appends one UTC snapshot. `by_board` stores pairs of total and outside-DT counts. Changes in these pairs or subsystem counts count even if the global total stays flat. Repeated counts keep the original date and source pins. The generator reports signed changes in remaining targets since baseline and since the previous run. Fixed so far is the net reduction from baseline, floored at zero. Added coverage can increase the total. A clean board has zero scored matches in this audit.

Review and commit the Markdown and JSON together. For experiments, use a separate `--output` directory or `--history PATH` to keep the series comparable. The standalone `index.html` is a publication artifact. The weekly and manual **board audit** workflow uploads all three files. On main a separate job commits the checklist and history only when the counts change. Publishing the live dashboard is separate and needs no report credentials in CI.

## Interpreting the counts

- The inventory comes from `boards.yml`. Hardware facts and validation states come from the corresponding `Boards/*.md`. Missing primary trees are explicitly marked. A board with no matches can still have unknown issues.
- Each checkbox counts once per board, source file and repair target. Repeated uses in one file share a line list. Shared code can affect several boards. A board-coded property follows its spelling in code and its actual consumers in DT. Counts measure cleanup sites, not independent bugs or test failures.
- The scanner preprocesses primary Apple trees and firmware variants and uses `dtc -T` to resolve overrides and source locations. It converts floating-point cells to IEEE-754 bits for stock dtc. Policy markers, board-named properties, nonzero fixed framebuffer ranges, local bring-up comments and identical peripheral properties in separate definitions are candidates. Zero-filled firmware reservations, physical retention sequences and shared SoC TODOs do not count.
- Comparisons use the same SoC and chip variant. J713 is the T8132 reference. Elsewhere the scanner prefers the most covered set of functional nodes, then the fewest scored matches and board ID. Different labels, missing includes, different resources and board-named branches need review. Check routing, physical port counts, panel timing, sensor population and calibration before sharing anything. Identical node properties do not imply identical children.
- A disabled controller can be enabled by Aura. Only a held-off speaker card or a local disable with a broken validation row counts. Keep speaker protection in place. Static status alone is unscored. The primary tree supplies the comparison and status baseline. Variants also contribute policy and comment checks.
- C, headers, Rust and assembly under Linux `drivers/` and `sound/` and Aura `src/` and `rust/` are searched for board strings, compatibility tables and board-named branches. Comments, common test paths, panel names, firmware filenames and codec descriptors are filtered. Mesa scans `src/` for the same patterns and includes C++ files. Numeric Aura and Mesa IDs require a known chip and board pair. Unrecognized numeric IDs, generated strings, aliases, new labels and out-of-tree services need manual review. This is a static audit, not proof that an exception is removable.
