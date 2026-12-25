---
name: 'Optional: Side channels (C, B, A)'
regex: ^Optional:\ Side\ channels\ \(C,\ B,\ A\)$
due_at: '2027-03-01T18:00:00Z'
points_possible: 2
assignment_group: ^LAB1$
published: true
grading_type: points
grading_standard: ^Numbers\ for\ letters$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: Implementation
  long_description: Quality of implementation
  ratings:
  - description: Good
    long_description: Good implementation of at least one chosen
      countermeasure.
    points: 1
  - description: Reasonable
    long_description: Reasonable implementation of at least one chosen
      countermeasure.
    points: 0.5
  - description: Not sufficient
    long_description: None of the implemented countermeasures have a good
      enough implementation.
    points: 0
- description: Reasoning
  long_description: Quality of reasoning
  ratings:
  - description: 'Correct, nuanced, explicit'
    long_description: Correct, nuanced reasoning for motivating correctness of
      the chosen countermeasure(s) and making explicit any assumptions on the
      runtime, compiler, hardware, etc. that made your countermeasure secure.
    points: 1
  - description: 'Mostly correct, basic reasoning, explicit'
    long_description: Mostly correct, basic reasoning for motivating
      correctness of the chosen countermeasure(s) and making explicit any
      assumptions on the runtime, compiler, hardware, etc. that made your
      countermeasure secure.
    points: 0.5
  - description: Not sufficient
    long_description: None of the implemented countermeasures have a good
      enough implementation.
    points: 0
use_rubric_for_grading: true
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

Grading criteria (C gives 1 point, B 1.5 and A 2):

  ---------------------------------------------------------------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  C                                                                                        B                                                                                                                                                                                                                                                                A
  Reasonable implementation of chosen countermeasure. Clear reasoning with few mistakes.   Good implementation of chosen countermeasure(s). Mostly correct, basic reasoning for motivating correctness of the chosen countermeasure(s) and making explicit any assumptions on the runtime, compiler, hardware, etc. that made your countermeasure secure.   Good implementation of chosen countermeasure(s). Correct, nuanced reasoning for motivating correctness of the chosen countermeasure(s) and making explicit any assumptions on the runtime, compiler, hardware, etc. that made your countermeasure secure.
  ---------------------------------------------------------------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Use of AI:** The purpose is that you choose and implement a
countermeasure and argue why it is effective. The countermeasure, the
reasoning and the document must be your own, not generated by AI. You
may use AI to study cache side channels. If you are stuck, you may ask
an AI for a hint, as you would ask a TA. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-side-channels.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-side-channels.md
```
