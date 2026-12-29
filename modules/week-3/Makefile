MODULE ?= Week 3 (calendar week 4)
MODULE_RE ?= Week 3
PULL_COURSE ?= tilkry26
PULL_MODULE_RE ?= $(MODULE_RE)

PAGES += lecture-zkp-protocols.html
PAGES += lecture-mpc-protocols.md
PAGES += lecture-non-cryptographic-attacks.html

ASSIGNMENTS += assignments/prep-usability-seminar.md
ASSIGNMENTS += assignments/optional-secure-mpc.md
ASSIGNMENTS += assignments/hac-ch14-efficient-implementation.md
ASSIGNMENTS += assignments/stealing-keys-radio.md
ASSIGNMENTS += assignments/optional-side-channels.md
ASSIGNMENTS += assignments/seminar-usability.md
ASSIGNMENTS += assignments/optional-cryptopals-set-7.md
ASSIGNMENTS += assignments/optional-cryptopals-set-8.md

QUIZZES += INL1Quiz-zkp.json
QUIZZES += INL1Quiz-mpc.json
QUIZZES += INL1Quiz-sidechannels.json

SLIDES += ${COURSE_DIR}/zk-slides.pdf
SLIDES += ${COURSE_DIR}/zk-notes.pdf

include ../module.mk

${COURSE_DIR}/zk-slides.pdf: lecture-zk/slides.pdf
	${LINK}

${COURSE_DIR}/zk-notes.pdf: lecture-zk/notes-student.pdf
	${LINK}

lecture-zk/slides.pdf::
	${MAKE} -C lecture-zk slides.pdf

lecture-zk/notes-student.pdf::
	${MAKE} -C lecture-zk notes-student.pdf

# Note: Canvas treats module/page selectors as regexes.
.PHONY: pull-pages
pull-pages:
	canvaslms pages view --html -c "${COURSE}" -M "${MODULE_RE}" -p "Lecture.*ZKP protocols" > lecture-zkp-protocols.html
	canvaslms pages view --html -c "${COURSE}" -M "${MODULE_RE}" -p "Lecture.*Non-cryptographic attacks" > lecture-non-cryptographic-attacks.html
	canvaslms pages view -c "${COURSE}" -M "${MODULE_RE}" -p "Lecture.*MPC protocols" > lecture-mpc-protocols.md

.PHONY: pull-assignments
pull-assignments:
	@mkdir -p assignments
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "Preparation for usability seminar" > assignments/prep-usability-seminar.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "Preparation for usability seminar" > assignments/prep-usability-seminar.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "Secure multi-party computation" > assignments/optional-secure-mpc.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "Secure multi-party computation" > assignments/optional-secure-mpc.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "HAC Ch 14" > assignments/hac-ch14-efficient-implementation.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "HAC Ch 14" > assignments/hac-ch14-efficient-implementation.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "Stealing Keys from PCs" > assignments/stealing-keys-radio.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "Stealing Keys from PCs" > assignments/stealing-keys-radio.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "Optional: Side channels" > assignments/optional-side-channels.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "Optional: Side channels" > assignments/optional-side-channels.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "MANDATORY Seminar.*usability" > assignments/seminar-usability.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "MANDATORY Seminar.*usability" > assignments/seminar-usability.md
	$(call pull_cryptopals_sets,7 8)
