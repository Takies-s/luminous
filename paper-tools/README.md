# Paper tools — professional export for `../paper.md`

Source of truth stays `../paper.md` (private luminous). These tools only reformat/export; no claim changes.

## Build everything
```bash
bash paper-tools/build.sh        # or: make -C paper-tools all check
```
Outputs: `references.bib`, `figures-tables.md`, `paper.tex`, `paper.pdf`.

## Pieces
- `make_bib.py` — parses refs [1]–[96] → `references.bib` (keys `ref01`…`ref96`, URLs/DOIs/arXiv kept, verbatim entry in `note`) + `figures-tables.md` inventory (Figures 1–3 Mermaid, Tables 1–8).
- `pandoc.yaml` + `preamble.tex` — Pandoc defaults + LaTeX preamble (booktabs/longtable, hyperref, captions). `make -C paper-tools tex` → `paper.tex`.
- `build_pdf.py` — ReportLab PDF fallback when no LaTeX engine; Makefile auto-uses XeLaTeX if present.
- Deps: `pip install --user pypandoc-binary reportlab` (build.sh installs if missing). Optional: TeX Live (`xelatex`) for true LaTeX PDF, `mmdc` (mermaid-cli) to render Figures 1–3 as images instead of source blocks.

## Notes
- Citations remain `[n]` to match the paper; to switch to citeproc, rewrite `[n]` → `[@refNN]` and set `citeproc: true` in `pandoc.yaml`.
- Regenerate after any `paper.md` edit; do not hand-edit generated files.
- GitHub: push only after Review PASS (private luminous, batch save).
