---
# GENERATED from ta/labs/cryptopals/cryptopals.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Optional: Cryptopals set 4'
regex: ^Optional:\ Cryptopals\ set\ 4$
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
- module: '^Week 2 \('
  position: 11
---
Solve [Cryptopals set 4: Stream crypto and
randomness](https://cryptopals.com/sets/4).

**The set is about** more attacks on CTR and CBC, length extension
attacks on hash-based MACs, and timing attacks on HMAC.

**You need from before:** Your CTR code from set 3, your CBC bit-flipping
code from set 2 (challenge 16), and the decrypted text from set 1
(challenge 7).

**To pass (0.5 points):**
solve at least 7 of the 8 challenges, upload
your code and explanations, and present them to a TA.

**Challenges 28 and 30** ask you to find an implementation of SHA-1 and
MD4 in your language, since you need to change its internal state. You
may use code that you find for this. State where it comes from.

**Read the [rules for all
sets]($WIKI_REFERENCE$/pages/cryptopals-rules-for-all-sets) before you
start.** They say what to upload, how to present, when you may use
libraries, and how you may work with others.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The code for the challenges and your explanations must be
your own, not written by AI. See the rules for all sets for what you may
use AI for, and for the AGENTS.md file to give an AI agent.
