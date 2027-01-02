.PHONY: all
all: trnsfr-results.sh trnsfr-results.pdf

.INTERMEDIATE: trnsfr-results.tex
trnsfr-results.pdf: trnsfr-results.nw
	${NOWEAVE.pdf}

trnsfr-results.sh: trnsfr-results.nw
	${NOTANGLE.sh}
	chmod +x $@

# noweb.mk's rules map a test's name to a source with the same name, so this
# one, for a source with a hyphen, is tangled here.
test_trnsfr_results.py: trnsfr-results.nw
	notangle -R'[[$@]]' $< | cpif $@

.PHONY: test
test: test_trnsfr_results.py
	pytest -q $<

.PHONY: clean
clean:
	${RM} test_trnsfr_results.py
	${RM} -R __pycache__ .pytest_cache
	${RM} trnsfr-results.aux
	${RM} trnsfr-results.fdb_latexmk
	${RM} trnsfr-results.fls
	${RM} trnsfr-results.log
	${RM} trnsfr-results.sh
	${RM} trnsfr-results.tex
	${RM} trnsfr-results.toc
	${RM} trnsfr-results.tex trnsfr-results.pdf

INCLUDE_MAKEFILES=../makefiles
include $(INCLUDE_MAKEFILES)/noweb.mk
