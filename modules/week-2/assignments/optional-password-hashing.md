---
name: 'Optional: Password hashing'
regex: ^Optional:\ Password\ hashing$
due_at: '2027-03-01T18:00:00Z'
points_possible: 1.5
assignment_group: ^LAB1$
published: true
grading_type: points
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: 'Measuring hash cost'
  long_description: >-
    The student measures the wall-clock cost of a single hash for PBKDF2,
    bcrypt, scrypt and Argon2id across a range of each function's cost
    parameters, and presents the result as a table or plot of cost versus
    parameter. (If argon2-cffi is unavailable the other three suffice, if the
    student says so.) The numbers are reproducible and the method is described.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      Cost measured for the functions across a parameter range and presented
      as a table or plot; method reproducible.
    points: 0.5
  - description: Fail
    long_description: Measurements missing, not reproducible, or for a single parameter only.
    points: 0
- description: 'Choosing parameters'
  long_description: >-
    Given a per-login time budget (for example 100 ms), the student chooses
    concrete parameters for at least one function from their own measurements,
    and explains for each parameter how changing it changes the cost an attacker
    pays per verification. The argument is framed as maximising the attacker's
    cost per guess under the defender's budget.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      Parameters chosen from the measurements for the stated budget, with a
      correct per-parameter account of the effect on attacker cost per guess.
    points: 0.5
  - description: Fail
    long_description: No budget-based choice, or the effect of the parameters on attacker cost is wrong or missing.
    points: 0
- description: 'The reading and analysis'
  long_description: >-
    A short written analysis that relates the measured per-hash cost to a real
    adversary with better hardware (GPUs, ASICs), qualitatively and about cost
    scaling, with reference to the reading. The student does not need to run any
    such attack; the analysis is about how cost scales, not about procedure.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      Correct qualitative argument about how attacker cost scales with better
      hardware, grounded in the reading and in the student's own measurements.
    points: 0.5
  - description: Fail
    long_description: No written analysis, or claims not grounded in the reading or the measurements.
    points: 0
# TODO(teacher): rubric parts for the two recovery tasks and the decryption task
# TODO(teacher): raise points_possible when those parts are added (now 1.5 = the three parts above, 0.5 each)
modules:
- module: '^Week 2 \('
  position: 14
---
This lab is about how passwords are *stored*, and about the one knob a defender
controls there: how expensive it is to check a single password guess.

**Background.** A server that checks passwords should never store them in the
clear. The standard, per [NIST SP 800-63B §5.1.1.2][nist], is to store a
*salted hash*: the verifier "SHALL store memorized secrets in a form that is
resistant to offline attacks" and they "SHALL be salted and hashed using a
suitable one-way key derivation function". The salt is a random value stored
next to the hash. Its job, as [RFC 8018 §4.1][rfc8018] puts it, is that "it is
difficult for an opponent to precompute all the keys, or even the most likely
keys, corresponding to a dictionary of passwords" — so an attacker cannot reuse
one precomputed table across accounts, and two users with the same password get
different hashes.

**Why not just one SHA-256?** A single fast hash is an excellent primitive in
most places, but a poor choice for password *storage*, and the reason is exactly
its speed. If checking one guess costs the attacker almost nothing, then a
stolen hash file can be attacked at the full rate of the attacker's hardware.
The defender's goal is the opposite: NIST describes the purpose of a password
hash as "to make each password guessing trial by an attacker who has obtained a
password hash file expensive and therefore the cost of a guessing attack high or
prohibitive" [[NIST SP 800-63B §5.1.1.2][nist]]. In other words, the one thing
you tune is the cost the attacker pays *per guess*, and you want it as high as
your own server can still afford on each legitimate login.

The functions below exist to make that cost tunable. (A survey of the landscape
is [Hatzivasilis 2017][hatz].)

## The tunable password-hashing functions

- **PBKDF2** ([RFC 8018 §4.2][rfc8018]) simply iterates an underlying PRF (an
  HMAC) many times. Its one cost parameter is the **iteration count** *c*.
  Iterating "served the purpose of increasing the cost of producing keys from a
  password, thereby also increasing the difficulty of attack"; mathematically an
  iteration count of *c* adds about `log2(c)` bits against brute force. NIST
  recommends the iteration count "be as large as verification server performance
  will allow, typically at least 10,000 iterations". PBKDF2 is *not* memory-hard.
- **bcrypt** ([Provos & Mazières 1999][bcrypt]) is built on an expensive key
  schedule and has a single **cost (work) factor**. The paper's point is that
  "the computational cost of any secure password scheme must increase as hardware
  improves", so it presents "two algorithms with adaptable cost": the work factor
  is meant to be raised over the years as machines get faster.
- **scrypt** ([RFC 7914][rfc7914]) is **memory-hard**: "it is based on
  memory-hard functions, which offer added protection against attacks using
  custom hardware". It has three parameters: a CPU/memory **cost parameter N**, a
  **block size r**, and a **parallelisation parameter p**.
- **Argon2** ([RFC 9106][rfc9106]) won the Password Hashing Competition (PHC):
  "In July 2015 we announced Argon2 as a winner" [[PHC][phc]]. It is a
  memory-hard function with three cost parameters: a **memory size m**, a number
  of **passes / time cost t** ("used to tune the running time independently of
  the memory size"), and a **degree of parallelism p**. It has three variants;
  **Argon2id** is the primary recommended one ("Argon2id MUST be supported by any
  implementation of this document") and is the one to use for password storage.

Memory-hardness is the reason scrypt and Argon2 exist: a function whose cost is
dominated by memory is harder to speed up with the massively parallel, cheap
arithmetic of a GPU or a custom ASIC, because memory does not get cheap in the
same way (see the analysis part below). This is a cost argument, not a
guarantee: the specifications themselves document time–space trade-off attacks
that recover some of the attacker's advantage (for Argon2, [RFC 9106 §7.2][rfc9106]).

## Part 1 — Measure the cost of a hash (0.5 p)

Measure the **wall-clock time of a single hash** for each of PBKDF2, bcrypt,
scrypt and Argon2id, as you vary each function's cost parameter over a range.
Any language is fine; the libraries are standard. In Python, for example:

- PBKDF2: `hashlib.pbkdf2_hmac('sha256', pw, salt, iterations)` — vary
  `iterations`;
- bcrypt: the `bcrypt` package — vary the `rounds` (work factor);
- scrypt: `hashlib.scrypt(pw, salt=salt, n=N, r=r, p=p, ...)` — vary `N` (and
  note the effect of `r`);
- Argon2id: the `argon2-cffi` package (`argon2.low_level.hash_secret_raw` with
  `type=argon2.low_level.Type.ID`) — vary `time_cost` and `memory_cost`.

Time each setting several times and report a representative value (for example
the median). **Produce a table or a plot of cost versus parameter** for each
function. If you cannot install `argon2-cffi`, measure the other three and say
so. (Hardware matters: run everything on the same machine and state which.)

What to look for while you do it: which parameter buys you cost linearly? Which
one also costs *memory*, and how does that show up in the time? You will use
these numbers in Part 2.

## Part 2 — Choose parameters for a budget (0.5 p)

A defender has a **per-login time budget** — say the course server can spend
**100 ms** verifying one password without the login feeling slow. Using *your*
measurements from Part 1:

1. For at least one of the functions, pick concrete parameters whose single-hash
   cost lands near the budget.
2. For **each** parameter of that function, explain what happens to the cost an
   **attacker** pays *per verification* when you increase it — and therefore how
   many guesses per second they get for a fixed amount of hardware.
3. State the design goal in one sentence: you are choosing parameters to
   **maximise the attacker's cost per guess** subject to staying within the
   defender's budget.

This is the whole game of defensive parameter selection. Note the asymmetry you
can create with a memory-hard function: raising the memory parameter costs the
attacker memory *and* time per guess, which is exactly the resource a GPU/ASIC
attacker would rather not spend.

## Part 3 — The reading and the analysis (0.5 p)

Write a short analysis (a few paragraphs) that relates your measured per-hash
cost to a **real adversary with better hardware** — GPUs and ASICs. This is
**qualitative and about cost scaling**; you do not run any attack. Ground it in
the reading. Address at least:

- Why a fast single hash collapses under such an attacker, while a tuned
  password hash does not scale down nearly as cheaply. [RFC 7914 §1][rfc7914]
  frames it well: even when the iteration count is raised so verification time
  stays constant, "the cost of finding a password by using a brute-force attack
  implemented in hardware drops each year", because circuits get smaller and
  more parallel; scrypt and Argon2 aim to blunt exactly that.
- What memory-hardness buys against custom hardware, and what it does *not* — cite
  the trade-off attacks the specs acknowledge ([RFC 9106 §7.2][rfc9106]).
- How your chosen parameters from Part 2 would (or would not) hold up if the
  attacker had, say, a GPU farm instead of one CPU core.

<!-- TODO(teacher): Task — recover the two given password hashes -->

<!-- TODO(teacher): Task — decrypt the file whose key is a password -->

> **Note.** Two password-recovery tasks and one file-decryption task, and the
> points for them, are added to this lab by the teacher. The parts above
> (Parts 1–3) are the parameter/measurement/reading half of the lab.

## To pass

Upload your code, your tables/plots and your written analysis, and present them
to a TA. Parts 1–3 give 0.5 points each.

**Deadline:** the deadline is recommended, not enforced. You can also present or
submit later, at the latest in Lab Week in June.

## Reading

- [NIST SP 800-63B, Digital Identity Guidelines §5.1.1.2 (Memorized Secret
  Verifiers)][nist]
- [RFC 8018 — PKCS #5: Password-Based Cryptography (PBKDF2), §§4.1–4.2][rfc8018]
- [Provos & Mazières, *A Future-Adaptable Password Scheme* (bcrypt), USENIX
  1999][bcrypt]
- [RFC 7914 — The scrypt Password-Based Key Derivation Function][rfc7914]
- [RFC 9106 — Argon2 Memory-Hard Function for Password Hashing][rfc9106]
- [The Password Hashing Competition][phc]
- [Hatzivasilis, *Password-Hashing Status*, Cryptography 2017 (survey)][hatz]

[nist]: https://pages.nist.gov/800-63-3/sp800-63b.html
[rfc8018]: https://www.rfc-editor.org/rfc/rfc8018.txt
[bcrypt]: https://www.usenix.org/legacy/events/usenix99/provos/provos.pdf
[rfc7914]: https://www.rfc-editor.org/rfc/rfc7914.txt
[rfc9106]: https://www.rfc-editor.org/rfc/rfc9106.txt
[phc]: https://www.password-hashing.net/
[hatz]: https://doi.org/10.3390/cryptography1020010

**Use of AI:** The purpose of Parts 1–3 is that *you* measure the cost of these
functions, reason about parameter choice, and write the analysis yourself. That
measurement code, the parameter reasoning and the written analysis must be your
own, not written by AI, and **turn off AI code completion** (such as Copilot)
for your own solution code. You may ask an AI to explain a concept from the
reading, or for help with general plotting or timing boilerplate that is not the
point of the lab, as you would ask a TA. If you are stuck, ask for a hint, not
the solution. See [Use of generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-password-hashing.md)
for this assignment in your working folder; it tells the agent these rules. From
a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-password-hashing.md
```
