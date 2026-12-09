TEX = Generative_Modeling_Notes.tex
PDF = Generative_Modeling_Notes.pdf

.PHONY: all figures pdf clean

all: figures pdf

figures:
	python3 generate_figures.py

pdf: $(TEX)
	lualatex -interaction=nonstopmode -halt-on-error $(TEX)
	lualatex -interaction=nonstopmode -halt-on-error $(TEX)

clean:
	rm -f *.aux *.log *.out *.toc *.fdb_latexmk *.fls *.synctex.gz
