# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with
code in this repository.

## Build Commands

```bash
# Initialize submodules (required before first build)
git submodule update --recursive --init

# Build everything from the repository root (plain `make` only enters
# modules/overview)
make all

# Build a specific lecture module
cd modules/week-1/lecture-intro && make

# Common module targets
make              # Build default target (usually slides PDF)
make notes.pdf    # Build article-format notes
make slides.pdf   # Build presentation slides
make clean        # Remove built PDFs
make distclean    # Full clean including generated dependencies

# Canvas LMS synchronization (from weekly module directory)
make pull                  # Pull pages, assignments, and quizzes from Canvas
make pull-pages            # Pull only Canvas pages
make pull-assignments      # Pull only assignments
make pull-quizzes          # Export quizzes to JSON

make push                  # Push pages, assignments, and quizzes to Canvas
make push-pages            # Push only Canvas pages
make push-assignments      # Push only assignments
make push-quizzes          # Push quiz metadata (not questions)
make push-quizzes-questions # Push quiz with questions (--replace-items)

make force-push            # Force push all (ignores timestamps)
make force-push-pages      # Force push all pages
make force-push-quizzes-questions # Force push quizzes with questions
```

## Build System

Uses pdfLaTeX with latexmk and biber for bibliography (the default in
`makefiles/`; `PDFLATEX="latexmk -xelatex -use-make -8bit"` on the command
line gives XeLaTeX). `make` can exit with 0 although LaTeX failed, so check the
log for lines that start with `!`. Key requirements:
- `-shell-escape` flag (for minted code highlighting)
- Output goes to `ltxobj/` directory; symlinks created at module root
- Makefiles in `makefiles/` submodule provide tex.mk, noweb.mk, doc.mk, etc.
- Weekly modules include `../module.mk` for Canvas integration targets

## Repository Architecture

The repository is migrating from standalone **topic modules** to Canvas
LMS-integrated **weekly modules**. The weekly structure under `modules/` is
the current and target architecture.

**Weekly Modules** (primary structure):
```
modules/
├── module.mk           # Shared Canvas LMS build rules
├── week-1/             # Introduction and ciphers
├── week-2/             # Hash functions and asymmetric crypto
├── week-3/             # Zero-knowledge proofs
├── week-4/             # through week-9, etc.
└── week-labweek/       # Laboratory week
```

**Legacy Topic Modules** (migration source):
- `intro/` - Introduction to cryptography (can't be built any more; replaced
  by `modules/week-1/lecture-intro`)
- `shared-key/` - Symmetric key encryption (can't be built any more; replaced
  by `modules/week-1/lecture-ciphers`)
- `sidechannels/` - Side-channel attacks (still built)

**Supporting Directories**:
- `project/` - Student assignments (INL1Written scenario problems)
- `applications/` - Real-world case studies (Signal, digital postbox)
- `evaluation/` - Grading and result processing

**Git Submodules**:
- `makefiles/` - Modular build system
- `didactic/` - Pedagogical LaTeX package (variation theory support)
- `bibsp/` - Bibliography styling
- `beamer-didactic/` - Beamer presentation theme
- `ta/` - **Private**: literate lab sources with solutions and the TA guide
  (see Lab Sources below); not fetched by default

## Lab Sources

The labs are written as literate sources in the private repository
`OpenSecEd/appliedcrypto-ta`, the submodule `ta/`. It holds solutions, so
nothing from it may be copied here by hand, quoted in a commit message or
described in a pull request. For each such lab, this repository has

- a link, `modules/week-N/lab-<lab>`, to the lab's directory in `ta/`;
- the lab's name in `LABS` (optional) or `MANDATORY_LABS` (mandatory) in that
  week's `Makefile`;
- generated, committed copies: `assignments/optional-<lab>.md`,
  `modules/ai-agents/optional-<lab>.md` and the lab's data, if any; a
  mandatory lab's copies have no `optional-` in their names. Each has a
  line saying that it is generated (JSON files and word lists can't have one).
  **Never edit a copy**: edit the source.

Three labs have pages with other names, or several pages: `aes`,
`cryptopals` and `cryptanalysis`. They have no link and aren't in `LABS`,
so `make labs` leaves them out, and their pages are in `ASSIGNMENTS` and
`PAGES` as usual. Their copies are generated all the same, with

```bash
make -C ta/labs/<lab> publish check-public PUBLIC=$PWD
```

The pages of side channels, secure multi-party computation and ProVerif
belong to other teachers. They have no such line, and `publish` leaves
them alone; `check-public` says whether the source still agrees with them.

**New labs in Canvas.** `make push` only changes what is there: for a lab
that Canvas doesn't have, `canvaslms` stops with an error, and nothing
after it is pushed. Don't add `--create` to the rules in `module.mk`. They
would then make a second copy each time a name changes. Create a new lab
once, by hand, here in a course `COURSE`:

```bash
canvaslms --no-cache assignments edit --create -c COURSE \
  -f modules/week-2/assignments/LAB.md
```

Several new labs in the same module are created in the order of their
`position:`. Then set how students hand in, in the web interface, since
`canvaslms` can't: *Submission Type* Online, *File Uploads*. A new
assignment takes no uploads before that.

**The labs of 2027.** The five new ones exist in `tilkry27`, unpublished and
with their upload types set: authenticated encryption, computational
hardness, password hashing, the shared folder, and key derivation and TLS.
Don't create them again there. What is left, when the branch with the labs
is on `master`, and in this order:

1. Push week 1, with `make push-assignments` in `modules/week-1`. Don't
   wait with this one: until it is done, the page on cryptanalysis in
   Canvas links to an agent file that has got a new name on `master`.
2. Transfer the results of earlier rounds right after that, with
   `admin/trnsfr-results.sh` and `--dry-run` first, so that returning
   students see their results before they start. It needs the new name of
   the cryptanalysis from step 1, and stops if a name is missing.
3. Publish the new labs: change `published:` in the source of each lab, and
   push weeks 2 and 5.
4. Push the overview pages together with step 3 or after it, since they name
   the new labs. Then push the other weeks as usual.

The submodule has `update = none` in `.gitmodules`, so that the usual
`git submodule update` works for those without access. With access, turn it
on once per clone, and it then follows the others:

```bash
git submodule init ta
git config submodule.ta.update checkout
git submodule update ta
```

To change a lab:

```bash
# 1. Edit modules/week-N/lab-<lab>/<lab>.nw, commit it in ta/ and push that
#    first; otherwise nobody else can fetch the commit used here.
# 2. Generate the copies, and check that they match the sources:
cd modules/week-N && make labs && make check-labs
# 3. Commit the copies together with ta/ here.
```

## Canvas LMS Integration

Weekly modules integrate with Canvas LMS using the `canvaslms` CLI tool.

**Configuration Variables** (set in each week's Makefile):
```makefile
COURSE ?= tilkry26           # Target course for push operations
PULL_COURSE ?= tilkry25      # Source course for pull operations
COURSE_DIR ?= $(HOME)/public_html/tilkry  # Published slides directory
MODULE ?= Week 1 (calendar week 3)        # Canvas module name
MODULE_RE ?= Week 1          # Regex pattern for module matching
```

**File Types**:
- `.html` - Canvas page content (pushed to Pages)
- `assignments/*.md` - Assignment descriptions (pushed to Assignments)
- `INL1Quiz-*.json` - Quiz definitions with questions (pushed to Quizzes)

**Match by name, never by Canvas id.** The `regex:` in a page's or
assignment's front matter is `^` plus the escaped title (Python
`re.escape`) plus `$`, e.g. `^Optional:\ Cryptopals\ set\ 1$`. Canvas ids
change when the material is copied to the next course round, so a file
that matches on an id stops working there. To rename an item, push once
with the old title in `regex:` and the new one in `name:`/`title:`, then
change `regex:`.

**Typical Workflow**:
```bash
# Pull content from previous year's course
cd modules/week-2
make pull-pages
make pull-assignments

# Edit content locally, then push to current course
make push-pages
make push-assignments

# For quizzes, use --replace-items to update questions
make push-quizzes-questions
```

## Module Structures

### Weekly Module Pattern (`modules/week-*/`)

Canvas-integrated weeks containing lectures and assignments:
```
week-1/
├── Makefile                  # Defines PAGES, ASSIGNMENTS, QUIZZES, SLIDES
├── lecture-intro.html        # Canvas page content
├── lecture-ciphers.html
├── INL1Quiz-ciphers.json     # Quiz with questions
├── assignments/              # Assignment markdown files
│   ├── hac-ch6-stream-ciphers.md
│   └── ...
├── lecture-intro/            # Lecture content module
│   ├── contents.tex
│   ├── slides.tex
│   └── notes.tex
└── lecture-ciphers/
    └── ...
```

### Lecture Module Pattern (`modules/week-*/lecture-*/`)

LaTeX content generating slides and notes:
```
lecture-intro/
├── Makefile           # Module-specific build rules
├── contents.tex       # Main content (input by slides/notes)
├── slides.tex         # Beamer presentation entry point
├── notes.tex          # Article-format notes entry point
├── abstract.tex       # Module summary
├── preamble.tex       # LaTeX preamble customizations
├── figs/              # Figures and diagrams
└── ltxobj/            # Build output directory
```

**Dual Output**: Same `contents.tex` generates both `notes.pdf` (article
format via beamerarticle) and `slides.pdf` (Beamer presentation).

### Legacy Topic Module Pattern (`intro/`, `shared-key/`, `sidechannels/`)

Standalone modules from original course structure:
```
shared-key/
├── Makefile
├── contents.tex
├── shared-key-slides.tex    # Named after module
├── abstract.tex
├── README.md
└── video.md
```

Content from these modules is being reorganized into the weekly structure.

## AI Policy and Student Agent Files

The Canvas page `modules/overview/ai-policy.md` ("Use of generative AI")
states the rule: students may use AI to study, but not for the purpose of
an assignment. Every assignment and INL1Quiz has a short "Use of AI" note
at the end of its description.

`modules/ai-agents/<assignment>.md` are instructions for students' AI
agents, one per task assignment (the eight Cryptopals sets share
`optional-cryptopals.md`). Students save them as `AGENTS.md`; they
are named differently here so that agents working in this repository
don't read them as instructions. The notes link to them, and give a
`curl -o AGENTS.md` line (for Cryptopals on the common rules page,
`week-1/cryptopals.md`), as raw files on GitHub's `master` branch, so a
change goes live when it is merged to `master`. Keep a file, its
assignment's "Use of AI" note and the policy page consistent.

## Critical Aspects and Their Evidence

`modules/overview/critical-aspects/` holds the research behind the lectures and
quizzes. `literature.md` lists, per topic, what learners find difficult, the
critical aspect we infer from it, the course outcome and a suggested variation.
Evidence is marked (b) a study documents the difficulty, or (c) none found, so
the aspect is our hypothesis. Sources, with provenance, are in
`evidence-D.bib`; the searches are in `search-appendix-D.tex`. Read the topic's
rows before writing its deck or quiz.

## Quiz Management

Quizzes are stored as JSON files and synchronized with Canvas.

**File Naming**: `INL1Quiz-<topic>.json` (e.g., `INL1Quiz-ciphers.json`)

**Export from Canvas**:
```bash
canvaslms quizzes export -Ic "${COURSE}" -a "^INL1Quiz Ciphers$" > INL1Quiz-ciphers.json
```

**Push to Canvas** (metadata only):
```bash
canvaslms quizzes edit -c "${COURSE}" -f "INL1Quiz-ciphers.json"
```

**Push with Questions** (replaces all questions):
```bash
canvaslms quizzes edit -c "${COURSE}" -f "INL1Quiz-ciphers.json" --replace-items
```

## Code Style

- Break lines at 80 columns
- Lines continuing to next should end with whitespace before the break
- Put different sections in separate files and `\input` from `contents.tex`
- Use `\ltnote{}` for pedagogical reasoning (kept separate from student content)

## Pedagogical Framework

This course uses **variation theory of learning** and **pure question-based
learning (pQBL)**. The `didactic` package provides semantic environments
(exercise, activity, question) that are color-coded in Beamer. Pedagogical
notes explaining design choices belong in `\ltnote{}` commands, not in
student-facing text.
