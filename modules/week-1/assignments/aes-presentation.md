---
# GENERATED from ta/labs/aes/aes.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Mandatory: AES presentation'
regex: ^Mandatory:\ AES\ presentation$
due_at: '2027-03-01T18:00:00Z'
points_possible: 1.5
assignment_group: ^LAB1$
published: true
grading_type: letter_grade
grading_standard: ^P/F$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: Kattis test cases
  long_description: How many of the test cases on Kattis do their AES
    implementation pass.
  points: 0.5
  ratings:
  - description: 100%
    long_description: They pass all test cases (100%).
    points: 0.5
  - description: < 100%
    long_description: They pass less than 100% of the test cases on Kattis.
    points: 0
- description: Explanation
  long_description: How well do they explain their code and the AES algorithm.
  points: 1
  ratings:
  - description: Can explain the code
    long_description: Can explain the code and the algorithm.
    points: 1
  - description: Can't explain the code
    long_description: Cannot explain the code and algorithm sufficiently.
    points: 0
rubric_settings:
  title: AES presentation
  free_form_criterion_comments: false
  hide_score_total: false
  hide_points: false
use_rubric_for_grading: true
modules:
- module: '^Week 1 \('
  position: 10
---
*Overview:*
This is the second part of the lab [Implement AES (Kattis
Problem)][implementation], where you turned the standard for AES into a
program. Now you explain the program and the cipher to a teaching
assistant.

*Learning objectives:*
After this assignment, you should be able to:

- explain how AES encrypts a block, with the standard's terms and your own
  code;
- explain what each step of AES is for, by what would go wrong without it.

## Task

Present and explain your own AES code to a TA. Your implementation must
have passed before that. There is nothing to hand in.

Have the code with you. Be ready to follow a block through your program,
from the input to the output, and to say what each step does and what it
is for.

**When:** during the course you can book a presentation slot, in the
calendar in Canvas. You can also present in a lab session, if there is
nobody in the queue who wants help. If you have finished the mandatory lab
*Authenticated encryption with a library* too, you can present both in
the same slot.

**To pass:**
you present and explain your AES code to a TA.

This assignment is mandatory for the grade E.

**Deadline:** the deadline is recommended, not enforced. You can also
present later, at the latest in Lab Week in June.

**Use of AI:**
The purpose is that you can explain AES and your
implementation yourself. Prepare and give the presentation yourself;
while preparing, you may let an AI quiz you on AES. See [Use of
generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/aes-presentation.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/aes-presentation.md
```

[implementation]: $CANVAS_COURSE_REFERENCE$/assignments/Mandatory%3A%20Implement%20AES%20%28Kattis%20Problem%29
