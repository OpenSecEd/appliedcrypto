# The shared Lean project.  Its own files are tangled from common.nw; the
# lectures' files come from the lectures (see check.py).
#   make fetch     once: Mathlib's prebuilt files
#   make check     every lecture's proofs, and the ones here
TANGLED=	check.py common.py common.txt lakefile.toml \
		Reading.lean Prob.lean Prog.lean
# The lectures that have Lean proofs in their proofs.nw.
LECTURES=	$(patsubst %/proofs.nw,%,$(shell \
		  grep -ls '^import Tilkry' ../week-*/*/proofs.nw))

.PHONY: all
all: ${TANGLED}

${TANGLED}: common.nw
	@notangle -R"[[$@]]" $< > $@ && test -s $@ || { ${RM} $@; \
	  echo "$@: a chunk is missing or empty in $<"; exit 1; }

common.tex: common.nw
	noweave -x -n -delay -t2 $< > $@

# Only the parts of Mathlib that the proofs import, and what they need.
.PHONY: fetch
fetch: ${TANGLED}
	lake exe cache get $$(cat *.lean ${LECTURES:=/proofs.nw} | \
	  sed -n 's/^import \(Mathlib.*\)/\1/p' | sort -u)

.PHONY: check
check: ${TANGLED}
	python3 common.py
	for d in ${LECTURES}; do ${MAKE} -C $$d check-proofs || exit 1; done

.PHONY: clean
clean:
	${RM} ${TANGLED} common.tex
	${RM} -R Tilkry __pycache__
