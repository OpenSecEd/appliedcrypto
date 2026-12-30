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
EXAMPLES+=	examples/parts.py examples/disk.py

contents.tex: contents.nw

# Attacks and checked proofs: two appendices, literate programs of their
# own.  The models are for ProVerif: X-Y.pvl is a variant of the protocol
# in X.pv, and X-Y.txt is the answer that the notes print.
ATTACKS+=	$(foreach v,letter-no-card letter-no-reader,\
		examples/$v.pvl examples/$v.txt)
ATTACKPY+=	$(foreach v,login oldlogin morning oldcard thief lockout length,\
		examples/$v.py)
PROOFS+=	$(foreach v,login-full letter-full,\
		examples/$v.pvl examples/$v.txt)
PROOFS+=	examples/crypto.pvl examples/login.pv examples/letter.pv
PROOFS+=	examples/login-table.txt
PROOFS+=	examples/proverif.py
PROOFS+=	examples/lean.py examples/lean.txt
PROOFS+=	examples/Login.lean examples/Disk.lean
SRC+=		attacks.tex proofs.tex
EXAMPLES+=	${ATTACKS} ${ATTACKPY} ${PROOFS}

attacks.tex: attacks.nw
proofs.tex: proofs.nw

${ATTACKS}: attacks.nw
$(filter-out %.py,${PROOFS}): proofs.nw
${ATTACKS} $(filter-out %.py,${PROOFS}):
	@mkdir -p ${@D}
	notangle -R"[[$(notdir $@)]]" $< > $@
	@test -s $@ || { echo "$@ is empty"; ${RM} $@; exit 1; }

$(filter %.py,${PROOFS}): proofs.nw
	@mkdir -p ${@D}
	${NOTANGLE.py}
	@test -s $@ || { echo "$@ is empty"; ${RM} $@; exit 1; }

${ATTACKPY}: attacks.nw
	@mkdir -p ${@D}
	${NOTANGLE.py}
	@test -s $@ || { echo "$@ is empty"; ${RM} $@; exit 1; }

# Runs every program, which stops if the text about it isn't true, and every
# model and proof, and compares the answers with the printed ones.  Only this
# target needs ProVerif and Lean; the notes build without them.
.PHONY: check-proofs
check-proofs: ${EXAMPLES}
	@for f in ${EXAMPLES}; do \
	  test -s $$f || { echo "$$f is empty or missing"; exit 1; }; \
	done
	@for p in examples/disk.py ${ATTACKPY}; do \
	  python3 $$p > /dev/null || exit 1; echo "$$p: as the text says"; \
	done
	@command -v proverif >/dev/null || \
	  { echo "ProVerif is not installed: nothing was checked"; exit 1; }
	python3 examples/proverif.py
	python3 examples/lean.py
# end

# The generic %.py: %.nw pattern does not match across the examples/
# directory boundary, so spell out one rule per suffix.
# A program that no chunk makes would be an empty file, which Python runs
# without an error; so an empty one is an error here.
examples/%.py: contents.nw
	@mkdir -p ${@D}
	${NOTANGLE.py}
	@test -s $@ || { echo "$@ is empty"; ${RM} $@; exit 1; }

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
	${RM} contents.tex attacks.tex proofs.tex
	${RM} ${EXAMPLES}


# PROJECT: adjust the relative path to the shared makefiles submodule.
INCLUDE_MAKEFILES=../../../makefiles
include ${INCLUDE_MAKEFILES}/tex.mk
include ${INCLUDE_MAKEFILES}/noweb.mk
