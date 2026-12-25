MODULE ?= Week 2 (calendar week 3)
MODULE_RE ?= Week 2
PULL_COURSE ?= tilkry26
PULL_MODULE_RE ?= $(MODULE_RE)

PAGES += lecture-hash-functions.html
PAGES += lecture-applied-hash-functions.html
PAGES += lecture-asymmetric-crypto.html

SLIDES += ${COURSE_DIR}/one-way-slides.pdf
SLIDES += ${COURSE_DIR}/applied-hash-slides.pdf
SLIDES += ${COURSE_DIR}/pubkey-slides.pdf

QUIZZES += INL1Quiz-hash.json
QUIZZES += INL1Quiz-asymmetric.json

ASSIGNMENTS += assignments/hac-ch9-hash-functions.md
ASSIGNMENTS += assignments/hac-ch8-public-key-encryption.md
ASSIGNMENTS += assignments/hac-ch11-digital-signatures.md
ASSIGNMENTS += assignments/applied-hash-blockchains.md
ASSIGNMENTS += assignments/applied-hash-logging.md
ASSIGNMENTS += assignments/optional-cryptopals-set-4.md
ASSIGNMENTS += assignments/optional-cryptopals-set-5.md
ASSIGNMENTS += assignments/optional-cryptopals-set-6.md
ASSIGNMENTS += assignments/optional-authenticated-encryption.md
ASSIGNMENTS += assignments/optional-computational-hardness.md

include ../module.mk

${COURSE_DIR}/one-way-slides.pdf: lecture-hash-functions/one-way-slides.pdf
	${LINK}

${COURSE_DIR}/applied-hash-slides.pdf: lecture-applied-hash/slides.pdf
	${LINK}

${COURSE_DIR}/pubkey-slides.pdf: lecture-asymmetric-crypto/pub-key-slides.pdf
	${LINK}

# Note: Canvas treats module/page selectors as regexes.
.PHONY: pull-pages
pull-pages:
	canvaslms pages view --html -c "${COURSE}" -M "${MODULE_RE}" -p "Cryptographic hash functions" > lecture-hash-functions.html \
		|| canvaslms pages view --html -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -p "Cryptographic hash functions" > lecture-hash-functions.html
	canvaslms pages view --html -c "${COURSE}" -M "${MODULE_RE}" -p "Applied hash functions" > lecture-applied-hash-functions.html \
		|| canvaslms pages view --html -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -p "Applied hash functions" > lecture-applied-hash-functions.html
	canvaslms pages view --html -c "${COURSE}" -M "${MODULE_RE}" -p "Asymmetric crypto" > lecture-asymmetric-crypto.html \
		|| canvaslms pages view --html -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -p "Asymmetric crypto" > lecture-asymmetric-crypto.html

.PHONY: pull-assignments
pull-assignments:
	@mkdir -p assignments
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "HAC Ch 9" > assignments/hac-ch9-hash-functions.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "HAC Ch 9" > assignments/hac-ch9-hash-functions.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "HAC Ch 8" > assignments/hac-ch8-public-key-encryption.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "HAC Ch 8" > assignments/hac-ch8-public-key-encryption.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "HAC Ch 11" > assignments/hac-ch11-digital-signatures.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "HAC Ch 11" > assignments/hac-ch11-digital-signatures.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "Applied hash functions: Blockchains" > assignments/applied-hash-blockchains.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "Applied hash functions: Blockchains" > assignments/applied-hash-blockchains.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "Applied hash functions: Logging" > assignments/applied-hash-logging.md \
		|| canvaslms assignments view -c "${PULL_COURSE}" -M "${PULL_MODULE_RE}" -a "Applied hash functions: Logging" > assignments/applied-hash-logging.md
	$(call pull_cryptopals_sets,4 5 6)
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "^Optional: Authenticated encryption with a library$$" > assignments/optional-authenticated-encryption.md
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" -a "^Optional: Computational hardness$$" > assignments/optional-computational-hardness.md
