# The unsuffixed PDFs are the course's main language.  A bilingual deck
# also has drivers for the other edition, notes-sv.tex and slides-sv.tex,
# and builds their PDFs too; a single-language deck deletes those two
# drivers, and the list below drops their PDFs by itself.
PDFS=		notes.pdf slides.pdf notes-student.pdf
PDFS+=		$(patsubst %.tex,%.pdf,$(wildcard notes-sv.tex slides-sv.tex))

.PHONY: all
all: ${PDFS}

LATEXFLAGS+=	-shell-escape
# The example programs' terminal sessions are run and embedded with
# PythonTeX (didactic's \runpython[transcript]), so code and output cannot
# drift apart.
TEX_PYTHONTEX=	yes
# The two jobs of an edition share an output directory, so the second
# job would otherwise reuse the first job's PythonTeX cache.
PYTHONTEXFLAGS=	--interpreter python:python3 --rerun=always

# The deck is a literate program: contents.nw is the single source.
# contents.tex is woven from it and the example programs are tangled from
# it (the examples/ directory is all generated files).  noweb.mk provides
# the weave (tominted, which finds its bundled Pygments lexer itself) and
# the tangle rules.

# noweb.mk knows tangle rules only for some suffixes; declare any others
# this deck uses before including it.  (default_tangling gives each of
# them empty NOTANGLEFLAGS, which is what a teaching example wants.)
# autolang infers the minted lexer from the chunk name.
# NOWEB_SUFFIXES+=	.s .js
NOWEB_SUFFIXES+=	.lean

# Teaching examples must match the slides byte for byte: no #line
# directives in the tangled sources.  Add one line per compiled language
# the deck shows.
# NOTANGLEFLAGS.c=
# NOTANGLEFLAGS.cpp=
# NOTANGLEFLAGS.hs=

SRC+=		preamble.tex
SRC+=		abstract.tex contents.tex
SRC+=		design.tex
SRC+=		search-appendices.tex
# The appendices \input the generated hit-list tables; a regenerated table
# must trigger a rebuild even when no .tex source changed.
SRC+=		$(wildcard literature-search/*-full.tex)
SRC+=		ltnotes.bib

# One line per tangled example program.  Recaps re-display these files
# with \inputminted, so they must be built before the PDFs.
EXAMPLES+=	examples/classical.py
EXAMPLES+=	examples/groups.py
EXAMPLES+=	examples/repeats.py
EXAMPLES+=	examples/lengths.py
EXAMPLES+=	examples/keys.py
EXAMPLES+=	examples/grover.py
EXAMPLES+=	examples/machines.py
EXAMPLES+=	examples/pad.py
EXAMPLES+=	examples/twice.py
EXAMPLES+=	examples/seed.py
EXAMPLES+=	examples/aes.py
EXAMPLES+=	examples/flip.py
EXAMPLES+=	examples/padding.py
EXAMPLES+=	examples/photo.py
EXAMPLES+=	examples/camera.py
EXAMPLES+=	examples/ballot.py
EXAMPLES+=	examples/later.py
EXAMPLES+=	examples/field.py

# The penguin before it was encrypted, in the size of the two encrypted
# pictures.  Its drawing belongs to the project in week 8.
INKSCAPE?=	inkscape
SRC+=		figs/Tux.png
figs/Tux.png: ../../week-8/project/figs/Tux.svg
	${INKSCAPE} --export-type=png --export-height=1024 \
		--export-background=white --export-filename=$@ $<

contents.tex: contents.nw

# Attacks and checked proofs: two optional appendices, literate programs of
# their own (references/proofs-and-attacks.md in the didactic-decks skill).
# List every file that each of them tangles.
ATTACKS+=	examples/disk.py
ATTACKS+=	examples/ownnonce.py
ATTACKS+=	examples/decrypt.py
ATTACKS+=	examples/date.py
ATTACKS+=	examples/mirror.py
ATTACKS+=	examples/backup.py
ATTACKS+=	examples/order.py
PROOFS+=	examples/perfect.py examples/shannon.py
PROOFS+=	examples/stream.py examples/equal.py
PROOFS+=	examples/counter.py
PROOFS+=	examples/room.py
PROOFS+=	examples/search.py
PROOFS+=	examples/lean.py examples/lean.txt
PROOFS+=	examples/Ciphers.lean examples/Stream.lean
PROOFS+=	examples/Ask.lean examples/Session.lean
APPENDICES=	$(wildcard attacks.nw proofs.nw)
SRC+=		${APPENDICES:.nw=.tex}
EXAMPLES+=	${ATTACKS} ${PROOFS}

${ATTACKS}: attacks.nw
${PROOFS}: proofs.nw
${ATTACKS} ${PROOFS}:
	@mkdir -p ${@D}
	@notangle -R"[[${@F}]]" $< > $@ && test -s $@ || { ${RM} $@; \
	  echo "$@: a chunk is missing or empty in $<"; exit 1; }
	$(if $(filter %.py,$@),${NOWEB_PYCODEFMT})

# Runs the Python programs in ATTACKS and PROOFS; each must exit non-zero if
# what it shows or checks doesn't hold.  Another tool is run by such a program.
.PHONY: check-proofs
check-proofs: ${ATTACKS} ${PROOFS} examples/aes.py
	@for f in ${APPENDICES}; do noroots $$f; done | tr -d '<>[]' | \
	while read -r p; do case " $(notdir ${ATTACKS} ${PROOFS}) " in \
	  *" $$p "*) ;; *) echo "$$p: not listed in ATTACKS or PROOFS"; exit 1;; \
	  esac; done
	@test -z "$(wildcard proofs.nw)" || \
	  test -n "$(filter %.py,${PROOFS})" || \
	  { echo "proofs.nw: no Python program runs the checks"; exit 1; }
	@for p in $(filter %.py,${ATTACKS} ${PROOFS}); do \
	  echo "== $$p"; python3 $$p || exit 1; done
# end

# The generic %.py: %.nw pattern does not match across the examples/
# directory boundary, so spell out one rule per suffix.
examples/%.py: contents.nw
	@mkdir -p ${@D}
	${NOTANGLE.py}

.PHONY: examples
examples: ${EXAMPLES}

# Each driver sets its edition and inputs the shared body.
notes.pdf notes-sv.pdf notes-student.pdf: notes-body.tex
slides.pdf slides-sv.pdf: slides-body.tex

# PythonTeX writes its outputs (pythontex_data.pkl, py_*.stdout) into the
# output directory under names that do not say which job made them, and
# the two editions run different programs under the same instance
# numbers.  In one shared ltxobj, a job that latexmk rebuilds without
# rerunning PythonTeX prints the other edition's transcripts, without an
# error.  So each edition has its own output directory; the two jobs of
# one edition share it, as the two jobs of a single-language deck do.
# Exported, because latexmk -use-make asks a new make for
# ltxobj-sv/X.pytxmcr and .bbl; without the variable in its environment
# that make knows only ltxobj/ rules, and PythonTeX never runs for the
# -sv jobs (empty transcripts, exit 0).
notes-sv.pdf slides-sv.pdf: export TEX_OUTDIR=ltxobj-sv
notes-student.pdf: export TEX_OUTDIR=ltxobj-student

${PDFS}: ${SRC} ${EXAMPLES}


.PHONY: clean
clean:
	${RM} notes.pdf slides.pdf notes-student.pdf
	${RM} -R ltxobj-student
	${RM} contents.tex attacks.tex proofs.tex figs/Tux.png
	${RM} ${EXAMPLES}


# PROJECT: adjust the relative path to the shared makefiles submodule.
INCLUDE_MAKEFILES=../../../makefiles
include ${INCLUDE_MAKEFILES}/tex.mk
include ${INCLUDE_MAKEFILES}/noweb.mk
