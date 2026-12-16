---
name: 'Optional: Side channels (C, B, A)'
regex: ^408770$
due_at: '2027-03-01T18:00:00Z'
points_possible: 2.5
assignment_group: ^LAB1$
published: true
grading_type: points
grading_standard: ^Numbers\ for\ letters$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
modules:
- module: '^Week 3 \('
  position: 6
---
Modify your AES code in order to protect it against cache-based\
access-driven side channel attacks. Example of possible countermeasures
are\
- allocation of the AES table in non-cacheable memory\
- flush of the cache\
- selective eviction of cache lines that can be affected by secret
information\
- priming cache with data used\
- use of special AES assembler instructions\
- randomization of tables\
- spread each AES table entry over multiple lines

Select a countermeasure that fits your programming language and
environment (e.g. it is not possible to use AES instruction extensions
if you are not using C/C++/or similar). In some cases, even if your
language does not directly support some features (e.g. priming caches),
the same behavior can be implemented by standard operations (e.g. by
reading all elements of the SBox and assigning the result to a
variable). Write a small document (e.g. 2 pages) that explains why your
countermeasure is effective and explain assumptions that you have made
about your compiler/programming language/execution environment (e.g. I
assumed that stack is allocated in a different region of the SBox, I
assumed the compiler has allocated the SBox contiguously, I assumed
cache lines of 64 bits, \...).

Submit **one PDF file** with the document and your code in an appendix.
There is no peer review. **You must also present your solution** in a
presentation session (book a slot in the Canvas calendar).

**Deadline:** the deadline is recommended, not enforced. You can
also present or submit later, at the latest in Lab Week in June.

Grading criteria:

  ---------------------------------------------------------------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  C                                                                                        B                                                                                                                                                                                                                                                                A
  Reasonable implementation of chosen countermeasure. Clear reasoning with few mistakes.   Good implementation of chosen countermeasure(s). Mostly correct, basic reasoning for motivating correctness of the chosen countermeasure(s) and making explicit any assumptions on the runtime, compiler, hardware, etc. that made your countermeasure secure.   Good implementation of chosen countermeasure(s). Correct, nuanced reasoning for motivating correctness of the chosen countermeasure(s) and making explicit any assumptions on the runtime, compiler, hardware, etc. that made your countermeasure secure.
  ---------------------------------------------------------------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Use of AI:** The document and the code must be your own, not generated
by AI (turn off AI code completion). You may use AI to study
side-channel attacks, and ask it for a hint when you are stuck, as you
would ask a TA. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
