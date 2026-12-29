TEX := Generative_Modeling_Notes.tex
ENGINE ?= xelatex
PYTHON ?= python3
TEXFLAGS := -interaction=nonstopmode -halt-on-error

.PHONY: all figures pdf clean

all: figures
	$(MAKE) pdf

figures:
	$(PYTHON) generate_figures.py

pdf: $(TEX) $(wildcard lessons/*.tex) $(wildcard figures/*.pdf) $(wildcard figures/legacy/*.pdf)
ifeq ($(ENGINE),tectonic)
	$(ENGINE) $(TEX)
else
	$(ENGINE) $(TEXFLAGS) $(TEX)
	$(ENGINE) $(TEXFLAGS) $(TEX)
endif

clean:
	rm -f *.aux *.log *.out *.toc *.fdb_latexmk *.fls *.synctex.gz
