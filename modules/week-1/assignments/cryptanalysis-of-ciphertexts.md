---
name: 'Mandatory: Cryptanalysis of Ciphertexts'
regex: ^Mandatory:\ Cryptanalysis\ of\ Ciphertexts$
due_at: '2027-03-08T17:00:00Z'
points_possible: 3.0
assignment_group: ^LAB1$
published: true
grading_type: letter_grade
grading_standard: ^P/F$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
modules:
- module: '^Week 1 \('
  position: 7
---
You will receive an email with two challenge ciphertexts. \[There might
be some delay when these come, but I\'ll post an announcement when you
should expect them to arrive.\]

**Task:** Your task is to find the corresponding plaintexts. A
cryptanalysis is considered successful if you report a reasonably large
prefix of the plaintext as part of your written solution and give a
brief description of your analysis.

**Rules:** Do not receive or share anything concrete like: code,
writeups, ciphertexts, plaintexts, etc, but feel free to discuss the
generic problem with a friend and share ideas. In other words, you may
work on ideas in pairs, but you must write your own implementation,
execute solely your own implementation during analysis (apart from
general tools that the *Use of AI* note below allows), write your own
summary, and submit your own solution.

Each student receives unique ciphertexts encrypted with unique keys. The
ciphers can be be broken by systematically applying the techniques
covered in class. (Every ciphertext is in fact broken by some scripts
before emailing it to you to be sure!)

**Grading:** To get a passing grade you must successfully cryptanalyze
both ciphertexts.

**Deadline:** the deadline is recommended, not enforced. You can
also submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you break the ciphers. You may let an
AI write general tools, for example a function for frequency analysis,
but not code that breaks the ciphers, and don't give it your
ciphertexts. If you are stuck, you may ask an AI for a hint, as you
would ask a TA. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/cryptanalysis-of-ciphertexts.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/cryptanalysis-of-ciphertexts.md
```
