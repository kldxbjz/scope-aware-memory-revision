# Poster (11-768, poster session Tue 1 Dec 2026)

Draft of 2026-11-29. One page, 48 × 36 in (122 × 91 cm), landscape. Text and data figures are vector with
embedded fonts; the Approach panel embeds the selected PNG architecture figure.

## Files

- `poster.pdf`: the poster.
- `poster.tex`: the source (pdfLaTeX). The Approach panel uses `figures/architecture_selected.png`.
- `figures/architecture_selected.png`: the selected full architecture figure, included at its original aspect ratio.
- `figures/poster_main_results.*`, `figures/poster_readtime.*`: poster versions of the report's main-results and
  read-time figures (same data and colours, larger type, panels stacked), drawn by
  `figures_src/make_poster_figures.py` from `results/test_p12/report.json`,
  `results/posthoc/readtime_a_test.json`, `readtime_b_test.json` and `bigreader_test.json`.

## Build

```sh
pdflatex poster
```

To redraw the figures (needs matplotlib), from the repository root:
`python poster/figures_src/make_poster_figures.py . poster/figures`.

On Overleaf: upload the files of this folder as a project; the compiler is pdfLaTeX.

## Content

Every number is the report's (the result files in `results/` at commit `8c89308`). The example panel is the
report's worked example (test episode te-0114, SFT seed 0).

## Before printing

- Check the names and their order.
- The repository link (bottom right) points to a private repository; keep it for course staff or remove it.
- Order the PDF at 48 × 36 in, or at the nearest 4:3 size the print shop offers.
