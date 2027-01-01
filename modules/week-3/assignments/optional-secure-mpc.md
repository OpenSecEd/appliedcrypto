---
name: 'Optional: Secure multi-party computation'
# Canvas still has the old name, with (C, B, A).  After the first push,
# take the part in parentheses with the question mark away.
regex: ^Optional:\ Secure\ multi\-party\ computation(\ \(C,\ B,\ A\))?$
due_at: '2027-03-01T18:00:00Z'
points_possible: 2
assignment_group: ^LAB1$
published: true
grading_type: points
grading_standard: []
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: Part 1
  long_description: Single gate
  ratings:
  - description: Good
    long_description: "Correct and secure implementation of the gate\nCorrect
      report"
    points: 0.5
  - description: Not sufficient
    long_description: Wrong implementation of the gate
    points: 0
- description: Part 2
  long_description: Implementation
  ratings:
  - description: Good
    long_description: Correct, efficient, and secure implementation of the
      circuit w.r.t. the variant chosen
    points: 1
  - description: Reasonable
    long_description: Correct implementation of the circuit
    points: 0.5
  - description: Not sufficient
    long_description: Wrong implementation of the circuit
    points: 0
- description: Part 2 Report
  ratings:
  - description: 'Correct, nuanced, explicit'
    long_description: "Correct, nuanced reasoning for motivating which
      information is declassified and performance benefits of version
      B\nUsage of realistic examples"
    points: 0.5
  - description: Not sufficient
    long_description: "Implementation choices and declassification are not \
      \ motivated."
    points: 0
use_rubric_for_grading: true
modules:
- module: '^Week 3 \('
  position: 11
---
You will implement a single gate for a garbled circuit and use it to
implement a more complex application.

Instructions are in this
[document]($IMS-CC-FILEBASE$/main.pdf?wrap=1 "main.pdf"){.instructure_file_link
.instructure_scribd_file .inline_disabled target="_blank"
api-endpoint="$IMS-CC-FILEBASE$/main.pdf" api-returntype="File"}.

You do not need to peer review this assignment. **You must present your
solution** in a presentation session (book a slot in the Canvas
calendar).

**Deadline:** the deadline is recommended, not enforced. You can
also present or submit later, at the latest in Lab Week in June.

**Points:** up to 2 points, see the rubric.

**Use of AI:** The purpose is that you implement a garbled-circuit gate
and build the application from it. That code must be your own, not
written by AI. You may let an AI help with general programming that is
not part of the garbled circuit, such as reading input. If you are
stuck, you may ask an AI for a hint, as you would ask a TA. See [Use of
generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use
an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-secure-mpc.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/optional-secure-mpc.md
```
