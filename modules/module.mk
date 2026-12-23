COURSE ?= tilkry27
COURSE_DIR ?= $(HOME)/public_html/tilkry

LINK ?= mkdir -p $(dir $@) && ln -f $< $@ || cp $< $@ || echo "Failed to publish"

STAMPDIR := .pushed.d

# Backwards compat: old push stamps (unused).
# New stamps: .pushed-pages(.d) and .pushed-assignments(.d).


.PHONY: all
all:

.PHONY: pull pull-pages pull-assignments pull-quizzes
pull: pull-pages pull-assignments pull-quizzes

pull-pages:

pull-assignments:

pull-quizzes:

push-slides: ${SLIDES}

PUSH_STAMPDIR_PAGES := .pushed-pages.d
PUSH_STAMPDIR_ASSIGNMENTS := .pushed-assignments.d
PUSH_STAMPDIR_QUIZZES := .pushed-quizzes.d
PUSH_STAMPDIR_QUIZZES_QUESTIONS := .pushed-quizzes-questions.d

.PHONY: push push-pages push-assignments push-quizzes push-quizzes-questions
push: push-pages push-assignments push-quizzes

.PHONY: push-pages
ifeq ($(strip $(PAGES)),)
push-pages:
else
push-pages: .pushed-pages

.pushed-pages: $(addprefix $(PUSH_STAMPDIR_PAGES)/,$(PAGES))
	touch $@

$(PUSH_STAMPDIR_PAGES)/%: %
	@mkdir -p $(dir $@)
	canvaslms --no-cache pages edit -c "${COURSE}" $(if $(filter %.html %.html.md,$<),--html) -f "$<"
	touch $@
endif

.PHONY: push-assignments
ifeq ($(strip $(ASSIGNMENTS)),)
push-assignments:
else
push-assignments: .pushed-assignments

.pushed-assignments: $(addprefix $(PUSH_STAMPDIR_ASSIGNMENTS)/,$(ASSIGNMENTS))
	touch $@

$(PUSH_STAMPDIR_ASSIGNMENTS)/%: %
	@mkdir -p $(dir $@)
	canvaslms --no-cache assignments edit -c "${COURSE}" $(if $(filter %.html %.html.md,$<),--html) -f "$<"
	touch $@
endif

.PHONY: push-quizzes
ifeq ($(strip $(QUIZZES)),)
push-quizzes:
else
push-quizzes: .pushed-quizzes

.pushed-quizzes: $(addprefix $(PUSH_STAMPDIR_QUIZZES)/,$(QUIZZES))
	touch $@

$(PUSH_STAMPDIR_QUIZZES)/%: %
	@mkdir -p $(dir $@)
	canvaslms --no-cache quizzes edit -c "${COURSE}" --html -f "$<"
	touch $@
endif

.PHONY: push-quizzes-questions
ifeq ($(strip $(QUIZZES)),)
push-quizzes-questions:
else
push-quizzes-questions: .pushed-quizzes-questions

.pushed-quizzes-questions: $(addprefix $(PUSH_STAMPDIR_QUIZZES_QUESTIONS)/,$(QUIZZES))
	touch $@

$(PUSH_STAMPDIR_QUIZZES_QUESTIONS)/%: %
	@mkdir -p $(dir $@)
	canvaslms --no-cache quizzes edit -c "${COURSE}" --html -f "$<" --replace-items
	touch $@
endif

.PHONY: force-push force-push-pages force-push-assignments force-push-quizzes force-push-quizzes-questions
force-push: force-push-pages force-push-assignments force-push-quizzes

force-push-pages:
	for page in $$(ls *.md 2>/dev/null); do \
		echo "Pushing $$page to ${COURSE} ..."; \
		canvaslms pages edit --create -c "${COURSE}" -f "$${page}"; \
	done; \
	echo "Done."

force-push-assignments:
	for file in $$(ls assignments/*.md 2>/dev/null); do \
		echo "Pushing $$file to ${COURSE} ..."; \
		canvaslms assignments edit --create -c "${COURSE}" -f "$${file}"; \
	done; \
	echo "Done."

force-push-quizzes:
	for quiz in $$(ls *.json 2>/dev/null); do \
		echo "Pushing $$quiz to ${COURSE} ..."; \
		canvaslms quizzes edit --create -c "${COURSE}" -f "$${quiz}"; \
	done; \
	echo "Done."

force-push-quizzes-questions:
	for quiz in $$(ls *.json 2>/dev/null); do \
		echo "Pushing $$quiz (with questions) to ${COURSE} ..."; \
		canvaslms quizzes edit --create -c "${COURSE}" -f "$${quiz}" --replace-items; \
	done; \
	echo "Done."

# Pull the given Cryptopals sets, one assignment file per set. A file is only
# replaced when Canvas has the assignment.
define pull_cryptopals_sets
for n in $(1); do \
	f=assignments/optional-cryptopals-set-$$n.md; \
	canvaslms assignments view -c "${COURSE}" -M "${MODULE_RE}" \
		-a "^Optional: Cryptopals set $$n$$" > $$f.tmp \
		&& mv $$f.tmp $$f || { rm -f $$f.tmp; exit 1; }; \
done
endef
