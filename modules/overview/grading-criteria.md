---
title: Grading criteria
regex: ^Grading\ criteria$
published: true
front_page: false
editing_roles: teachers
modules:
- module: ^Course\ overview$
  position: 10
---
This page is the one place where the grading rules of the course are
stated. If another page seems to say something different, this page
applies (and please tell us, so that we can fix the other page).

## How the final grade is calculated

The course has two modules in LADOK:

- **INL1** (2.5 credits), graded P/F.
- **LAB1** (5 credits), graded A--F.

**Your course grade is your LAB1 grade, given that you have P on INL1.**

### INL1: P on all parts

You pass INL1 when you have P on all of these assignments (assignment
group INL1 in Canvas):

- INL1Quiz Ciphers
- INL1Quiz Hash functions
- INL1Quiz Asymmetric Cryptography
- INL1Quiz Zero-Knowledge Proofs
- INL1Quiz Secure Multi-Party Computation
- INL1Quiz Non-Cryptographic Attacks
- INL1Quiz Randomness
- INL1Written Peer Review
- INL1Written Final
- INL1Oral

INL1 does not affect the letter grade, but you need P to get a grade on
the course.

### LAB1: E from the mandatory assignments

You get E on LAB1 when you have passed all mandatory assignments:

| Mandatory assignment | Requirement for pass |
|----|----|
| Mandatory: Implement AES (Kattis Problem) | Kattis OK, 100% of the tests |
| Mandatory: AES presentation | you present and explain your AES code to a TA |
| Mandatory: Authenticated encryption with a library | your own challenge solved, all tasks done and correct, and you can run and explain your code to a TA |
| MANDATORY Preparation for usability seminar | completed (the preparation for the seminar) |
| MANDATORY Seminar: usability (Sonja) | attended and actively participated, few mistakes (or the compensation assignment completed) |
| MANDATORY Preparation for impact considerations seminar | completed (the preparation for the seminar) |
| MANDATORY Seminar: Impact considerations around crypto systems (Sonja) | attended and actively participated (or the compensation assignment completed) |
| MANDATORY Lab: Introduction to ProVerif (Karl and Jesper) | completed in a lab session, correct code |

: Mandatory assignments, all needed for E on LAB1.

**You present every lab briefly to a teaching assistant**, mandatory or
optional, in a lab session or in a presentation slot. The lab on ProVerif
you show to its teachers in its own lab session. Without the presentations
of the mandatory labs you cannot get E (or any passing grade). You can
present AES and the lab on authenticated encryption in the same slot.

### LAB1: higher grades from the optional assignments

Once you have E, each optional assignment that you pass gives you
points. The optional assignments are

| Optional assignment | Points |
|----|----|
| Optional: Cryptopals set 1, set 2, ..., set 8 | 0.5 for each set |
| Optional: Side channels | up to 2 |
| Optional: Secure multi-party computation | up to 2 |
| Optional: Cryptanalysis of Ciphertexts (two parts) | 0.5 per part, 1 in total |
| Optional: Shared folder on a public disk (two parts) | 0.5 per part, 1 in total |
| Optional: Computational hardness | 0.5 |
| Optional: Password hashing (two parts) | 0.5 per part, 1 in total |
| Optional: Key derivation and TLS (three parts) | 0.5 per part, 1.5 in total |

: Optional assignments and their points.

The eight Cryptopals sets are separate assignments, and you choose which
ones to do. Each assignment says what you need to do for its points.

**Shared folder on a public disk:** In this lab you build a shared
folder on a disk that everybody can read. There is no trusted server:
cryptography decides who can read the files, and lets readers notice
when the disk's operator cheats. In part 1 (0.5 points) you build the
folder with a crypto library, write down what it promises and against
whom, and present it to a TA. In part 2 (0.5 points) you are the
operator of another student's folder, and try to break its promises. You
can do part 1 only, but part 2 needs part 1. The lab opens after the
lecture on 20 January.

**If you took the course before:**

- If you already have a grade on LAB1 in LADOK, you are done with LAB1 for
  good. You don't have to do anything more, not even the mandatory lab
  that is new.
- Otherwise we move all your results from earlier rounds for you. You
  don't have to ask, sign up or hand in anything again. If you have
  several results on the same assignment, the best one counts.
- If you passed the cryptanalysis, it is still a pass on the
  cryptanalysis. It is part 1 of the lab now, and worth 0.5 points. Part 2
  is new, and you can do it for another 0.5 points.
- The lab on authenticated encryption is new and mandatory, so you do that
  one too, unless you have a grade on LAB1 in LADOK.

Add up the points (Σ) of your optional assignments. This gives your
LAB1 grade:

| LAB1 grade | Points from optional assignments | For example |
|----|----|----|
| E | none (all mandatory passed) | --- |
| D | Σ ≥ 0.5 | 1 Cryptopals set, or 0.5 points on Side channels |
| C | Σ ≥ 1.5 | 3 Cryptopals sets, or 1.5 points on Side channels |
| B | Σ ≥ 2.5 | 5 Cryptopals sets, or 2 points on Side channels and 1 Cryptopals set |
| A | Σ ≥ 4 | all 8 Cryptopals sets, or 2 points each on Side channels and Secure multi-party computation |

: Higher LAB1 grades, given E on the mandatory assignments.

**Example.** You have passed all mandatory assignments, so you have E.
You pass Cryptopals sets 1, 2 and 3 (0.5 points each, 1.5 in total).
Then Σ = 1.5, which is at least 1.5 but less than 2.5, so your LAB1
grade is C. If you also get 2 points on Side channels, Σ = 3.5 and
your LAB1 grade is B. With one more Cryptopals set, Σ = 4 and your LAB1
grade is A. If you also have P on INL1, your course grade is your LAB1
grade.

## Intended learning outcomes and grading criteria

The table shows how the intended learning outcomes (ILOs) are assessed
and what is expected for each grade.

  ------------------------------------------------------------------------------------------------------------------------------------------------------------------ --------------------------------------------------------------------------------------------------------------------------------------------------------------- --- ------------------------------------------------------------------------------------------------------------------------------------------------------- --- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  ILO                                                                                                                                                                E/P                                                                                                                                                             D   C                                                                                                                                                       B   A
  describe cryptographic concepts and explain their security properties,                                                                                             from simple examples                                                                                                                                                from simple system descriptions                                                                                                                             from complex system descriptions
  ASSESSMENT                                                                                                                                                         written assignments, formative: seminar exercises                                                                                                                                                                                                                                                                               
  use basic terminology in computer security and cryptography correctly                                                                                              with few mistakes                                                                                                                                                   with few and only minor mistakes                                                                                                                            with clear and concise explanations
  ASSESSMENT                                                                                                                                                         written assignments, labs submissions, lab solution presentations; formative: seminar exercises                                                                                                                                                                                                                                 
  find and use documentation of cryptographic libraries and standards,                                                                                               enough to solve labs and cover basics for discussions and hand-ins with some scientific resources                                                                                                                                                                                                                               
  ASSESSMENT                                                                                                                                                         written assignments, lab submissions; formative: seminar exercises                                                                                                                                                                                                                                                              
  identify and categorise threats against a cryptographic IT-system at a conceptual level, suggest appropriate countermeasures and present the reasoning to others   with some appropriate counter-measures and basic argumentation, with sufficient clarity for fellow students and for teachers to understand, with few mistakes       with some appropriate counter-measures and basic argumentation, with demonstrated correct understanding, with enough relevant detail and few tangents       with arguably most appropriate counter-measures and nuanced argumentation, with logical and pedagogical flow and concise expression of all (and only) relevant and correct details
  ASSESSMENT                                                                                                                                                         written assignments, labs submissions, lab solution presentations; formative: seminar exercises                                                                                                                                                                                                                                 
  ------------------------------------------------------------------------------------------------------------------------------------------------------------------ --------------------------------------------------------------------------------------------------------------------------------------------------------------- --- ------------------------------------------------------------------------------------------------------------------------------------------------------- --- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

