# Agent instructions that students download and save as AGENTS.md, one
# per assignment.  They are kept under other names here so that our own
# agents don't read them as instructions for this repository.
#
# make push   uploads each X.md to Canvas as ai-agents/X/AGENTS.md;
#             the assignments' "Use of AI" notes link to these files.

COURSE ?= tilkry27

AGENTS := $(filter-out README.md,$(wildcard *.md))
STAMPDIR := .pushed-agents.d

.PHONY: all push
all:
	@echo "Agent files: $(AGENTS)"
	@echo "Run 'make push' to upload them to ${COURSE}."

push: $(addprefix $(STAMPDIR)/,$(AGENTS))

$(STAMPDIR)/%.md: %.md
	@mkdir -p $(dir $@) .upload/$*
	cp $< .upload/$*/AGENTS.md
	canvaslms --no-cache files upload -c "${COURSE}" \
	  --folder "ai-agents/$*" .upload/$*/AGENTS.md
	rm -rf .upload/$*
	touch $@
