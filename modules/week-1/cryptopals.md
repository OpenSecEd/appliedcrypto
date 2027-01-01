---
# GENERATED from ta/labs/cryptopals/cryptopals.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
title: Cryptopals, rules for all sets
regex: ^Cryptopals,\ rules\ for\ all\ sets$
published: true
front_page: false
editing_roles: teachers
modules:
- module: '^Week 1 \('
  position: 11
---
*Overview:*
The [Cryptopals challenges](https://cryptopals.com/) let you implement
cryptography and then break it. They come in eight sets, and each set is
an optional assignment of its own. You choose which sets to do. In each
challenge you write a small program: a cipher, a protocol, or an attack
on one.

Each set is worth 0.5 points towards your LAB1 grade (see [Grading
criteria]($WIKI_REFERENCE$/pages/grading-criteria)). Do all eight and
you have the points for an A.

This page has the rules that hold for every set.

*Learning objectives:*
After a set, you should be able to:

- implement a cryptographic construction from its description, so that it
  gives the values that it should;
- carry out an attack on a construction or a protocol, and explain which
  assumption it breaks;
- say what would have stopped an attack, and why.

*Prerequisites:*
You can write programs in a language of your choice. For sets 1 to 4,
the lecture on ciphers, and for sets 4 and 7 also the one on hash
functions. For sets 5, 6 and 8, the lecture on asymmetric cryptography.

*Reading:*
The text of each challenge is the main reading. These are the
definitions of what you implement:

- For sets 1 to 4: the modes ECB, CBC and CTR in sections 6.1, 6.2 and
  6.5 of [NIST SP 800-38A](https://doi.org/10.6028/NIST.SP.800-38A).
- For set 4: HMAC in section 2 of [RFC
  2104](https://www.rfc-editor.org/rfc/rfc2104).
- For set 5: the password protocol SRP. Follow the formulas in the
  challenges. Sections 2.5.3 and 2.6 of [RFC
  5054](https://www.rfc-editor.org/rfc/rfc5054) have almost the same
  ones, but compute `k` with a hash, where the challenge has `k = 3`,
  and use SHA-1 instead of SHA-256.
- For set 6: the formats of PKCS #1 v1.5 in sections 7.2.1 and 9.2 of
  [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017), and DSA in
  Algorithm 11.56 of the course book, the [Handbook of Applied
  Cryptography](https://cacr.uwaterloo.ca/hac/).
- For set 8: elliptic curves in sections 15.1 to 15.3 of [Boneh and
  Shoup](https://toc.cryptobook.us/), and GCM in sections 6.3, 6.4 and
  7.1 of [NIST SP
  800-38D](https://doi.org/10.6028/NIST.SP.800-38D).

## Tasks

- Solve the challenges of the set.
- Upload a PDF or zip with code and explanations, as well as any
  non-general sources you used.
- Present: show and explain your solutions to a teaching assistant, in a
  lab session or in a presentation slot booked in the Canvas calendar.
  You may present several sets at the same time.

**Deadline:** the deadlines are recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

## To pass a set

- You have solved at least 80% of the challenges in the set: 7 of the 8
  challenges in sets 1--7, and 8 of the 10 in set 8. You choose which one
  or two to leave out.
- You can run your code, and explain the code and the algorithms
  correctly.

Each set is graded on its own, so a set counts even if you haven't
submitted the ones before it. But the sets build on each other: each
assignment says which earlier code you need. If you skipped the earlier
set, you may use a library for that code when there is one.

## Rules

Do not receive or share anything concrete like code, writeups,
ciphertexts or plaintexts, but feel free to discuss the generic problem
with a friend and share ideas. In other words, you may work on ideas in
pairs, but you must write your own implementation, execute solely your
own implementation during analysis (apart from general helpers that the
*Use of AI* note below allows), write your own summary, and submit your
own solution.

## Can we use libraries?

You can use any libraries you want as long as the problem does not ask
you to implement that. For example, set 2 challenge 10 asks you to
implement CBC mode by hand, so there you must not use a library for CBC
mode. Set 1 challenge 1 asks you to convert hex to base64, so there you
should not use a library for that. But set 1 challenge 7 doesn't ask you
to implement base64, so there you are free to use a library for it.

## What do we upload?

You can upload the code in a separate zip file, it does not have to be
in the PDF. If you want to put it in the PDF, that is also fine. During
the presentation you should be able to run the code, since the TA can
ask you to.

## Use of AI

The purpose is that you implement the attacks and constructions of the
challenges. That code and your explanations must be your own, not
written by AI. You may let an AI write general helpers that are not
themselves part of a challenge. If you are stuck, you may ask an AI for
a hint, as you would ask a TA. At the presentation you explain and run
your solution without AI. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-cryptopals.md)
in your working folder; it tells the agent these rules, and it is the
same file for all sets. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/optional-cryptopals.md
```
