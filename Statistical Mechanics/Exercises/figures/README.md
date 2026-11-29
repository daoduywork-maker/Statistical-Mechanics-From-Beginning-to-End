# Figures

Every figure of `exercise.tex` and `quiz1.tex` is pre-built as a PDF in this folder and loaded with
`\includegraphics{figures/<name>}`, so compiling the document does not redraw TikZ.
Each `<name>.tex` is the standalone source of `<name>.pdf` (11pt, same fonts as the notes).

Rebuild after editing a source:

    ./build.sh            # all figures
    ./build.sh <name>     # one figure

## Quiz 1 figures

The `quiz1_*` figures belong to `quiz1.tex` and Section 8 of `exercise.tex`. They redraw the
diagrams of Quiz 1 of the phase-diagram course in TikZ.

- `quiz1_lens`, `quiz1_pt`, `quiz1_agpr`, `quiz1_ternary` — the four problem diagrams
- `quiz1_sol_compound`, `quiz1_sol_profile`, `quiz1_sol_tx`, `quiz1_sol_ternary` — solution figures
- `quiz1_coords.py` — computes the lens curves and converts the ternary points to triangle
  coordinates (writes `quiz1_coords.json`)
- `make_quiz1_figs.py` — fills the coordinates into the TikZ templates

Regenerate after changing a coordinate:

    python3 quiz1_coords.py
    python3 make_quiz1_figs.py quiz1_coords.json .
    ./build.sh quiz1_lens quiz1_pt quiz1_agpr quiz1_ternary quiz1_sol_compound quiz1_sol_profile quiz1_sol_tx quiz1_sol_ternary

## Ternary homework figures

The `ternhw_*` figures belong to `ternary_homework.tex` (2022 homework of units 5–8, Problems 1–4 in the file). They redraw
the four projections of the homework slides on equilateral triangles and draw the solutions.

- `ternhw_p1`, `ternhw_p2`, `ternhw_p4`, `ternhw_p5` — the four problem diagrams
- `ternhw_s1`, `ternhw_s2` — solidification paths with tie lines and tie triangles (Problems 1, 2)
- `ternhw_s4_paths`, `ternhw_s4_sec` — liquid paths and vertical section CC' (Problem 3)
- `ternhw_s5_tri`, `ternhw_s5_sec` — tie triangles and vertical section UV (Problem 4)
- `ternary_hw_geometry.py` — slide coordinates, the three-phase curves and the affine map
- `make_ternary_hw_figs.py` — computes the paths, tie triangles and section crossings and writes the TikZ

Regenerate after changing a coordinate:

    python3 make_ternary_hw_figs.py
    ./build.sh ternhw_p1 ternhw_p2 ternhw_p4 ternhw_p5 ternhw_s1 ternhw_s2 ternhw_s4_paths ternhw_s4_sec ternhw_s5_tri ternhw_s5_sec

The temperatures of the two vertical sections are schematic, because the projections give none.
