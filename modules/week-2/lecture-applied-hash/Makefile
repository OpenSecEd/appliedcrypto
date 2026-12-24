INCLUDE_MAKEFILES?=../../../makefiles
include ${INCLUDE_MAKEFILES}/tex.mk

PDFS=slides.pdf notes.pdf

BIBFILES=fingerprinting/crypto.bib commitments/crypto.bib commitments/commitments.bib

all: ${PDFS}

FIGS+=	centralized.pdf p2p.pdf file-parts.pdf torrent-hashes.pdf
FIGS+=	git-objects.pdf git-commit.pdf git-challenge-2.pdf

SRC+=	contents.tex abstract.tex preamble.tex hash-review.tex
SRC+=	fingerprinting/contents.tex commitments/contents.tex
SRC+=	tutorial/contents.tex

DEPENDS+=	bibliography.bib bibsp.sty
DEPENDS+=	$(addprefix fingerprinting/fig/,${FIGS})

INCLUDE_BIBSP?=../../../bibsp
bibsp.sty:
	ln -s ${INCLUDE_BIBSP}/$@ $@

fingerprinting/crypto.bib commitments/crypto.bib \
$(addprefix fingerprinting/fig/,${FIGS}):
	${MAKE} -C $(dir $@) $(notdir $@)

bibliography.bib: ${BIBFILES}
	rm -f $@
	cat ${BIBFILES} | bibtool --preserve.key.case=on --print.deleted.entries=off -s -d -r biblatex -o $@

slides.pdf: slides.tex ${SRC} ${DEPENDS}
	set -e; latexmk -pdf -use-make -xelatex -8bit -shell-escape -output-directory=ltxobj slides.tex; while (grep "Rerun to get cross" ltxobj/slides.log); do latexmk -pdf -use-make -xelatex -8bit -shell-escape -output-directory=ltxobj slides.tex; done
	@if [ -e ltxobj/slides.xdv ] && [ ! -e ltxobj/slides.pdf ]; then xdvipdfmx -o ltxobj/slides.pdf ltxobj/slides.xdv; fi
	ln -sf ltxobj/slides.pdf slides.pdf

notes.pdf: notes.tex ${SRC} ${DEPENDS}
	set -e; latexmk -pdf -use-make -xelatex -8bit -shell-escape -output-directory=ltxobj notes.tex; while (grep "Rerun to get cross" ltxobj/notes.log); do latexmk -pdf -use-make -xelatex -8bit -shell-escape -output-directory=ltxobj notes.tex; done
	@if [ -e ltxobj/notes.xdv ] && [ ! -e ltxobj/notes.pdf ]; then xdvipdfmx -o ltxobj/notes.pdf ltxobj/notes.xdv; fi
	ln -sf ltxobj/notes.pdf notes.pdf

clean:
	rm -rf ltxobj
	rm -f slides.pdf notes.pdf

.PHONY: all
