# Project report

Revised on 2026-12-07. The report includes the saved experiment results and the completed 80-case error analysis.

- `main.tex`: English LaTeX source.
- `main.pdf`: PDF built from the current source (14 pages, including references and appendices).
- `custom.bib`: bibliography.
- `figures/`: report figures; generation scripts are in `figures_src/` in the repository.

## Figures

The main text includes the architecture, main test results, question-type comparison, reading/writing decomposition, and read-time controls. The appendix contains a worked example and the comparison across preference attributes. Detailed numerical tables are retained in the appendix.

Figures are available as vector PDF and PNG. The architecture also has an editable SVG version. To regenerate the architecture and result plots from the repository root (requires matplotlib):

```sh
python report/figures_src/make_overview_figures.py . report/figures
```

The main text fits within nine pages. Experiment tables and figures use the saved result files in `results/`. The error counts match `annotations/error_analysis/labels_scope.json` and `labels_crud.json`.

## Build

The report uses the official ACL two-column style, including the standard abstract indentation and text spacing. Detailed appendix tables and the worked example use single-column layouts.

For Overleaf, upload the project ZIP, select `main.tex` as the main document, and use XeLaTeX.

With pdfLaTeX, from this directory:

```sh
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Alternatively:

```sh
tectonic -X compile main.tex
```
