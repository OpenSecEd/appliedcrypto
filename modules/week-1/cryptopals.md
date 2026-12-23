---
title: Cryptopals, rules for all sets
regex: ^Cryptopals,\ rules\ for\ all\ sets$
published: true
front_page: false
editing_roles: teachers
modules:
- module: '^Week 1 \('
  position: 11
---
The [Cryptopals challenges](https://cryptopals.com/) let you implement
cryptography and then break it. They come in eight sets. In this course
each set is an optional assignment of its own, worth 0.5 points towards
your LAB1 grade (see [Grading
criteria]($WIKI_REFERENCE$/pages/grading-criteria)). You choose which
sets to do. Do all eight and you have the points for an A.

This page has the rules that hold for every set.

## Tasks

- Solve the challenges of the set.
- Upload a pdf or zip with code and explanations, as well as any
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
in the pdf. If you want to put it in the pdf, that is also fine. During
the presentation you should be able to run the code, since the TA can
ask you to.

## Use of AI

The purpose is that you implement the attacks and constructions of the
challenges. That code and your explanations must be your own, not
written by AI. You may let an AI write general helpers that are not
themselves part of a challenge. If you are stuck, you may ask an AI for
a hint, as you would ask a TA. At the presentation you explain and run
your solution without AI. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save [AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-cryptopals.md)
in your working folder; it tells the agent these rules, and it is the
same file for all sets. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-cryptopals.md
```
