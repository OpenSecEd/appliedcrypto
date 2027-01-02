---
# GENERATED from ta/labs/aes/aes.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Mandatory: Implement AES (Kattis Problem)'
regex: ^Mandatory:\ Implement\ AES\ \(Kattis\ Problem\)$
due_at: '2027-03-01T18:00:00Z'
points_possible: 1.0
assignment_group: ^LAB1$
published: true
grading_type: letter_grade
grading_standard: ^P/F$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: Kattis OK
  long_description: The submission in Kattis passes all test cases.
  points: 0.5
  ratings:
  - description: 100 % of the tests
    points: 0.5
  - description: < 100 % of the tests
    points: 0
- description: References
  long_description: Has added a list of references to the sources used. (There
    must be some source, since those who invented AES aren't taking this
    course.)
  points: 0.5
  ratings:
  - description: Has references
    points: 0.5
  - description: No references or uncertainties about them
    long_description: There are either no references provided, or it's unclear
      how the references were used.
    points: 0
rubric_settings:
  title: AES on Kattis
use_rubric_for_grading: true
modules:
- module: '^Week 1 \('
  position: 9
---
*Overview:*
From the outside, AES is a box: a key and a block of 16 bytes go in, and
16 other bytes come out. In this lab you open the box. You read the
standard that defines AES, FIPS 197, and turn it into a program, which
Kattis tests. Then you explain the program and the cipher to a teaching
assistant.

This assignment is the implementation. The explanation is an assignment of
its own, [AES presentation][presentation].

*Learning objectives:*
After both assignments, you should be able to:

- turn a standard for a cipher into a program that does exactly what the
  standard says;
- explain how AES encrypts a block, with the standard's terms and your own
  code;
- explain what each step of AES is for, by what would go wrong without it.

*Prerequisites:*
The lecture on ciphers. From it you need to know what a block cipher is:
the key chooses one way to replace every block by another, and whoever
has the key can undo it. You can write programs that work with bytes, XOR
and hexadecimal numbers. You don't need to know anything about finite
fields: the standard explains the arithmetic that it uses, in section 4.

*Reading:*

- [FIPS 197](https://doi.org/10.6028/NIST.FIPS.197-upd1), sections 2
  to 5, and its appendices A and B, which are worked examples. Section
  5.3 is about decryption, which you don't need here.
- When your program works, and if you want to know why the steps are as
  they are: the designers' own reasons, in sections 3 and 7 of [the
  Rijndael
  proposal](https://csrc.nist.gov/csrc/media/projects/cryptographic-standards-and-guidelines/documents/aes-development/rijndael-ammended.pdf).
  Rijndael is the cipher that became AES.

## Task

Implement AES encryption fully, from the standard, in any of the
[languages that Kattis supports](https://kth.kattis.com/languages). In a
higher-level language, such as Python or Java, your program may be too
slow, and then you have to make it faster. There is more about how
Kattis works in [its help](https://support.kattis.com).

1. Log in to [Kattis](https://kth.kattis.com).
2. Register for DD2520 in Kattis by clicking [I am a student taking this
   course and I want to register for it on
   Kattis](https://kth.kattis.com/courses/DD2520/tilkry27/register).
3. Go to [the course's page in
   Kattis](https://kth.kattis.com/courses/DD2520/tilkry27), and open the
   AES assignment and its list of problems. The problem *AES Encryption*
   says what your program gets as input and what it must print.
4. Implement AES encryption, and test it on Kattis.
5. Hand in, in Canvas, the ID of your submission in Kattis or its address.
   **Add references to all sources that you have used**, also if they are
   course material.

**To pass:**
your submission in Kattis passes all test cases (100 %), and you
have listed the sources that you used.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Rules:** You may discuss the problem in general with a friend, share
ideas, and work on the ideas in pairs. But don't receive or share
anything concrete, such as code, write-ups, plaintexts or ciphertexts.
Write your own implementation, run only your own implementation, write
your own summary, and hand in your own solution.

**Use of AI:**
The purpose is that you read the standard (FIPS 197) and
turn it into code, so you may not use AI for any of the code: no
AI-written or AI-fixed code, and AI code completion turned off. If you
are stuck, you may ask an AI for a hint, as you would ask a TA. See [Use
of generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/implement-aes-kattis.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/implement-aes-kattis.md
```

[presentation]: $CANVAS_COURSE_REFERENCE$/assignments/Mandatory%3A%20AES%20presentation
