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
| Mandatory: Cryptanalysis of Ciphertexts | successful cryptanalysis of both ciphertexts, analysis relevant and correct |
| Mandatory: Implement AES (Kattis Problem) | Kattis OK, 80% of the tests |
| Mandatory: AES presentation | you present and explain your AES code to a TA |
| MANDATORY Preparation for usability seminar | completed (the preparation for the seminar) |
| MANDATORY Seminar: usability (Sonja) | attended and actively participated, few mistakes (or the compensation assignment completed) |
| MANDATORY Preparation for impact considerations seminar | completed (the preparation for the seminar) |
| MANDATORY Seminar: Impact considerations around crypto systems (Sonja) | attended and actively participated (or the compensation assignment completed) |
| MANDATORY Lab: Introduction to ProVerif (Karl and Jesper) | completed in a lab session, correct code |

: Mandatory assignments, all needed for E on LAB1.

**The AES presentation is mandatory.** You cannot get E (or any passing
grade) without it.

### LAB1: higher grades from the optional assignments

Once you have E, each optional assignment that you pass gives you
points. The optional assignments are

| Optional assignment | Points |
|----|----|
| Optional: Cryptopals set 1, set 2, ..., set 8 | 0.5 for each set |
| Optional: Side channels (C, B, A) | C = 1, B = 1.5, A = 2 |
| Optional: Secure multi-party computation (C, B, A) | C = 1, B = 1.5, A = 2 |
| Optional: Authenticated encryption with a library | 0.5 |
| Optional: Computational hardness | 0.5 |
| Optional: Key derivation and TLS (three parts) | 0.5 per part, 1.5 in total |

: Optional assignments and their points.

The eight Cryptopals sets are separate assignments, and you choose which
ones to do. Each assignment says what you need to do for its points.

Add up the points (Σ) of your optional assignments. This gives your
LAB1 grade:

| LAB1 grade | Points from optional assignments | For example |
|----|----|----|
| E | none (all mandatory passed) | --- |
| D | Σ ≥ 0.5 | 1 Cryptopals set, or C on Side channels |
| C | Σ ≥ 1.5 | 3 Cryptopals sets, or B on Side channels |
| B | Σ ≥ 2.5 | 5 Cryptopals sets, or A on Side channels and 1 Cryptopals set |
| A | Σ ≥ 4 | all 8 Cryptopals sets, or A on both Side channels and Secure multi-party computation |

: Higher LAB1 grades, given E on the mandatory assignments.

**Example.** You have passed all mandatory assignments, so you have E.
You pass Cryptopals sets 1, 2 and 3 (0.5 points each, 1.5 in total).
Then Σ = 1.5, which is at least 1.5 but less than 2.5, so your LAB1
grade is C. If you also get A on Side channels (2 points), Σ = 3.5 and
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

