---
# GENERATED from ta/labs/cryptopals/cryptopals.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Optional: Cryptopals set 3'
regex: ^Optional:\ Cryptopals\ set\ 3$
due_at: '2027-03-01T18:00:00Z'
points_possible: 0.5
assignment_group: ^LAB1$
published: true
grading_type: points
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: Solved and explained
  long_description: At least 80 % of the set is solved, and the student can
    explain and run the code.
  ratings:
  - {description: Pass, points: 0.5}
  - {description: Not yet, points: 0}
use_rubric_for_grading: true
modules:
- module: '^Week 1 \('
  position: 14
---
Solve [Cryptopals set 3: Block & stream
crypto](https://cryptopals.com/sets/3).

**The set is about** the CBC padding oracle, CTR mode and what happens
when its nonce is reused, and the random number generator MT19937.

**You need from before:** Your CBC and padding code from set 2 and your
repeating-key XOR attack from set 1 (challenge 6).

**To pass (0.5 points):**
solve at least 7 of the 8 challenges, upload
your code and explanations, and present them to a TA.

**Challenges 19 and 20** attack the same mistake, a reused nonce in CTR
mode. In challenge 19 you guess your way forward, partly by hand. You
don't need to automate it completely, and the challenge text itself says
that the approach is suboptimal. In challenge 20 you solve the problem
statistically, in the same way as repeating-key XOR.

**Read the [rules for all
sets]($WIKI_REFERENCE$/pages/cryptopals-rules-for-all-sets) before you
start.** They say what to upload, how to present, when you may use
libraries, and how you may work with others.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The code for the challenges and your explanations must be
your own, not written by AI. See the rules for all sets for what you may
use AI for, and for the AGENTS.md file to give an AI agent.
