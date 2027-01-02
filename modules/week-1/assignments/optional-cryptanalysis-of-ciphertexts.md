---
# GENERATED from ta/labs/cryptanalysis/cryptanalysis.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Optional: Cryptanalysis of Ciphertexts'
regex: ^(Mandatory|Optional):\ Cryptanalysis\ of\ Ciphertexts$
due_at: '2027-03-08T17:00:00Z'
points_possible: 1
assignment_group: ^LAB1$
published: true
grading_type: points
grading_standard: []
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: 'Part 1: both ciphertexts broken and explained'
  long_description: For each of the two ciphertexts, the student gives a
    large enough prefix of the plaintext (not all of it, it is long),
    describes an analysis that is relevant and correct, and explains it at
    the presentation.
  points: 0.5
  ratings:
  - {description: Pass, points: 0.5}
  - {description: Not yet, points: 0}
- description: 'Part 2: modes of operation broken and explained'
  long_description: For each of the three ciphertexts, the student gives
    a prediction made before the run, the key and a large enough prefix of
    the plaintext, and explains what the mode does to the attack. The
    answers to task 3 are relevant and correct. At the presentation, the
    student can run the code and explain it. Needs part 1.
  points: 0.5
  ratings:
  - {description: Pass, points: 0.5}
  - {description: Not yet, points: 0}
use_rubric_for_grading: true
modules:
- module: '^Week 1 \('
  position: 7
---
*Overview:*
In this lab you break two classical ciphers. You get two ciphertexts of
your own, and find the plaintexts with the techniques from the lecture.
In the second part you get three more, made with modes of operation. You
predict what your programs will see in them, and then try to break them.

*Learning objectives:*
After this lab, you should be able to:

- find out what structure of the text a cipher leaves in the ciphertext, and
  use it to recover the key and the text;
- predict and explain what a mode of operation does to the patterns that an
  attack looks for;
- judge what a mode of operation needs from its block cipher, and argue for
  or against a change to a cipher.

*Prerequisites:*
The lecture on ciphers. Any programming language is fine.

*Reading:*
For part 1, the notes of the lecture on ciphers. For part 2 also the
definitions of CBC and counter mode in
[NIST SP 800-38A](https://doi.org/10.6028/NIST.SP.800-38A),
sections 6.2 and 6.5. Boneh and Shoup explain the modes in [A Graduate
Course in Applied Cryptography](https://toc.cryptobook.us/), sections
5.4.2 and 5.4.3, and the two worlds of task 3 (c) in section 4.4.1, where
they are called experiments.

## Introduction

The lab has two parts. Part 1 is task 1, where you break two classical
ciphers. Part 2 is tasks 2 and 3, where you use the programs from part 1.

Your two challenge ciphertexts for part 1 come as a comment on the
assignment in Canvas: open the assignment and look among the comments on
your submission. The three ciphertexts for part 2 come in a comment of
their own. Everybody gets them, also those who don't do the lab. We post
an announcement when they are there.

**Rules:** Do not receive or share anything concrete like: code,
writeups, ciphertexts, plaintexts, etc, but feel free to discuss the
generic problem with a friend and share ideas. In other words, you may
work on ideas in pairs, but you must write your own implementation,
execute solely your own implementation during analysis (apart from
general tools that the *Use of AI* note below allows), write your own
summary, and submit your own solution.

Each student receives unique ciphertexts encrypted with unique keys. The
ciphers can be broken by systematically applying the techniques
covered in class. (Every ciphertext is in fact broken by some scripts
before it is sent to you, to be sure!)

If you use an AI agent, save the file with its instructions before you
start; the *Use of AI* note says how.

## Tasks

1. **Break two ciphers.** Find the corresponding plaintexts of
   ciphertexts 1 and 2. A cryptanalysis is considered
   successful if you report a reasonably large prefix of the plaintext as
   part of your written solution and give a brief description of your
   analysis.

2. **Attack modes of operation.** The section *The ciphertexts of
   part 2* below says how ciphertexts 3, 4 and 5 are made.

   (a) *Predict, then run.* Write down for each of the three, before you
   run anything, what you think that your programs from task 1 will give,
   and why. Then run the programs on them as they are. What did they give?

   (b) *Break them.* Find the key and the plaintext of each of the three,
   with an attack that would work for any key. Describe what you changed in
   your programs, and why. To check your answer, encrypt your plaintext
   with your key and the `iv`, and compare with the ciphertext.

   (c) *Explain.* Compare ciphertext 3 with 4, and then 4 with 5. What do
   the counter, the chaining and the mixing each do to the patterns that
   your programs look for? Explain also each prediction that was wrong.

3. **Argue about the attack.** Short answers are enough, with the
   calculation where you need one.

   (a) Show with a calculation, for each of ciphertexts 3, 4 and 5, that
   the change you made in your programs works for every key and every
   plaintext.

   (b) A designer wants to repair ciphertext 5 and keeps the mixing secret
   too. The key then also decides how the letters are mixed: each letter
   that comes out is a sum of multiples of the letters that go in, modulo
   26, and the multiples are secret. The attacker knows the length of the
   blocks and the beginning of the plaintext. Can they find the rest? If
   so, how, and about how many blocks do they need to know? If not, why?

   (c) Counter mode has been [proved secure
   (IND-CPA)](https://doi.org/10.1109/SFCS.1997.646128) under a condition on
   the block cipher. An adversary hands over blocks, one at a time, and gets
   a block back for each. In world 0, a random key is drawn in the
   beginning, and the answers are `E(x)`. In world 1, the answer to each new
   `x` is a new random block, and the same `x` gets the same answer again.
   The condition is that no adversary can tell the two worlds apart. Do the
   two block ciphers in part 2 meet it? Describe an adversary, with the
   blocks that it hands over, when it answers 0 and 1, and its advantage, or
   argue that there is none. What does your answer say about the proof and
   ciphertext 3?

## The ciphertexts of part 2

Read this when you have done task 1.

Letters are numbers here: A is 0, B is 1, and so on up to Z, which is 25.
A block is as many letters as there are in the key. To add two blocks,
add them letter by letter modulo 26.

Each ciphertext has a key of its own, `k`. It is 5 to 20 random letters,
and every key of the same length is equally likely, except that a key that
repeats itself, such as ABCABC, isn't used. You don't get the key or its
length. Everything else is public. The first block of each ciphertext is a
random block, `iv`, which isn't secret. After it come the blocks `c_0`,
`c_1`, ... that encrypt the blocks `m_0`, `m_1`, ... of the plaintext. The
plaintext fills its last block. `E` is the block cipher.

**Ciphertext 3: counter mode.**

```
E(x) = x + k
c_i  = m_i + E(iv + i)
```

In `iv + i`, the block `iv` is read as a number in base 26, with the first
letter as the most significant one. So AAZ is followed by ABA, and ZZZ by
AAA.

**Ciphertext 4: CBC.**

```
E(x) = x + k
c_0  = E(m_0 + iv)
c_i  = E(m_i + c_(i-1))    for i > 0
```

**Ciphertext 5: CBC with mixing.** The same as ciphertext 4, but with
another block cipher:

```
E(x) = Mix(x) + k
```

`Mix` first replaces each letter in the block by the sum of itself and all
letters before it. Then it replaces each letter in the result by the sum of
itself and all letters after it. For example, the block 1, 2, 3 becomes
1, 3, 6 and then 10, 9, 6. So every letter that comes out depends on every
letter that goes in.

**To test your programs:** with the key BCD and the `iv` AAZ, the text
CATDOG gives

```
AAZDCVERJ    in counter mode
AAZDCVHSE    in CBC
AAZZYXIHU    in CBC with mixing
```

## What to upload

For part 1, a description of your analysis, with a reasonably large prefix
of each plaintext.

For part 2, a PDF with

- your predictions, written before you ran anything, and what your programs
  then gave;
- for each ciphertext, the key, a reasonably large prefix of the plaintext,
  and what you changed in your programs;
- your explanations in task 2(c), and your answers to task 3;

and your code, in the PDF or as a zip.

**To pass part 1:** you must successfully cryptanalyze both ciphertexts,
your analysis must be relevant and correct, and you can explain it when you
present it.

**To pass part 2:** you must successfully cryptanalyze all three
ciphertexts with your own programs, with predictions that you wrote before
you ran anything, and your explanations and your answers to task 3 must be
relevant and correct. When you present, you can run your code and explain
it. A wrong prediction is fine, if you explain it.

**Present:** hand in on the assignment in Canvas, and then show and explain
your solution briefly to a teaching assistant, in a lab session or in a
presentation slot booked in the Canvas calendar. You can present both parts
at the same time.

You can do part 1 alone. Part 2 needs part 1, which you may have passed in
an earlier year.

**Points:** each part gives 0.5 points.

**If you passed this lab in an earlier year,** when it was mandatory, that
is still a pass on this lab: it is your part 1, and gives 0.5 points. We
move it for you. You can do part 2 for another 0.5 points. If you already
have a grade on LAB1 in LADOK, you are done with LAB1 and don't have to do
anything. Otherwise you also do the mandatory lab on authenticated
encryption, which is new. See the page [Grading
criteria]($WIKI_REFERENCE$/pages/grading-criteria).

**Deadline:** the deadline is recommended, not enforced. You can
also submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you break the ciphers. You may let an
AI write general tools, for example a function for frequency analysis,
but not code that breaks the ciphers, and don't give it your
ciphertexts. If you are stuck, you may ask an AI for a hint, as you
would ask a TA.

In part 2, a function that encrypts a text with a key and an `iv` that you
give it is a general tool too, but not one that decrypts. Don't ask an AI
what your programs will give, what the modes or the mixing mean for your
attack, or how to answer task 3. The predictions, the explanations and the
answers are your own.

At the presentation you explain and run your solution without AI. See
[Use of generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-cryptanalysis-of-ciphertexts.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md \
  $url/modules/ai-agents/optional-cryptanalysis-of-ciphertexts.md
```
