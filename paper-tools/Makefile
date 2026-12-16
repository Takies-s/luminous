# Professional paper build. Run from caine-creative-ai/ :  make -C paper-tools pdf
# Pandoc: system pandoc, else pypandoc-binary user install (pip install --user pypandoc-binary reportlab)
PY ?= python3
export PYTHONPATH := $(HOME)/.local/lib/python3.12/site-packages:$(PYTHONPATH)
PANDOC ?= $(shell command -v pandoc || echo $(HOME)/.local/lib/python3.12/site-packages/pypandoc/files/pandoc)
ROOT := ..

all: bib tex pdf

bib: references.bib figures-tables.md
references.bib figures-tables.md: $(ROOT)/paper.md make_bib.py
	$(PY) make_bib.py

tex: paper.tex
paper.tex: $(ROOT)/paper.md pandoc.yaml preamble.tex references.bib
	cd $(ROOT) && $(PANDOC) --defaults paper-tools/pandoc.yaml paper.md -o paper-tools/paper.tex

# PDF: LaTeX if xelatex exists, else ReportLab fallback (build_pdf.py)
pdf: paper.pdf
paper.pdf: $(ROOT)/paper.md build_pdf.py
	@if command -v xelatex >/dev/null; then \
	  cd $(ROOT) && $(PANDOC) --defaults paper-tools/pandoc.yaml --pdf-engine=xelatex paper.md -o paper-tools/paper.pdf; \
	else echo "no xelatex: ReportLab fallback"; $(PY) build_pdf.py; fi

check:
	$(PY) -c "import re;d=open('paper.pdf','rb').read();print('pdf bytes',len(d),'pages~',len(re.findall(rb'/Type\s*/Page[^s]',d)))"
	grep -c '^@' references.bib

clean:
	rm -f paper.tex paper.pdf
.PHONY: all bib tex pdf check clean
