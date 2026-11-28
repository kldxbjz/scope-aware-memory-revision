# Project report

Revised on 2026-11-28. The report includes the saved experiment results and the completed 80-case error analysis.

- `main.tex`: English LaTeX source.
- `main.pdf`: PDF built from the current source (12 pages, including references and appendices).
- `custom.bib`: bibliography.
- `figures/`: the report figures and their source code.

The main text fits within nine pages. Experiment tables and figures use the saved result files in `results/`. The error counts match `annotations/error_analysis/labels_scope.json` and `labels_crud.json`.

## Build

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
