# Project report

Revised on 2026-11-28. The report includes the saved experiment results and the completed 80-case error analysis.

- `main.tex`: English LaTeX source.
- `main.pdf`: PDF built from the current source (13 pages, including references and appendices).
- `custom.bib`: bibliography.
- `figures/`: the report figures and their source code.

## Figures

The main text includes the architecture, main test results, question-type comparison, reading/writing decomposition, and read-time controls. The appendix contains a worked example and the comparison across preference attributes. Detailed numerical tables are retained in the appendix.

New figures are available as vector PDF and 300-DPI PNG. The architecture also has an editable SVG version. To regenerate the architecture and three result plots from the repository root (requires matplotlib):

```sh
python report/figures_src/make_overview_figures.py . report/figures
```

The main text fits within nine pages. Experiment tables and figures use the saved result files in `results/`. The error counts match `annotations/error_analysis/labels_scope.json` and `labels_crud.json`.

## Build

For an Overleaf upload, place `main.tex`, `custom.bib`, `acl.sty`, and `acl_natbib.bst` at the project root, with the `figures/` folder alongside them. Select `main.tex` as the main document and XeLaTeX as the compiler.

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
