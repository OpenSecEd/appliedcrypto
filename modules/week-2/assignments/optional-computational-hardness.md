---
name: 'Optional: Computational hardness'
regex: ^Optional:\ Computational\ hardness$
due_at: '2027-03-01T18:00:00Z'
points_possible: 0.5
assignment_group: ^LAB1$
published: false
grading_type: points
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
modules:
- module: '^Week 2 \('
  position: 15
---
How long does it take to find an ElGamal private key by trial and
error? In this assignment you measure it on short keys, and then you
estimate it for the key lengths that are recommended today.

**Your challenge.** You get your challenge in a comment on this
assignment, and usually also by e-mail with the file `challenge.json`
attached. In the comment it is either attached as that file or, if there
is no file, written in the comment itself: then copy everything from the
first `{` to the end of the comment and save it as `challenge.json`. It
is the same challenge either way. It holds a ladder of ElGamal public
keys and ciphertexts, one per *rung*. The rungs differ in the key
length, which for ElGamal is the length of the prime `p`, as in
"2048-bit ElGamal": 16, 20, 24, ..., 56, 64, 80, 96, 128, 192, 256, 384,
512, 768, 1024 and 1536 bits. Everything else is the same on every rung.
Each `p` is a safe prime, p = 2q + 1 where q is also prime, and the
generator is g = 2, which has order q. The private key x is chosen at
random from 2, ..., q - 1, so it is as long as the group allows. Up to
768 bits the primes are your own; the rungs of 1024 and 1536 bits use
published groups, [RFC 2409](https://www.rfc-editor.org/rfc/rfc2409)
group 2 and [RFC 3526](https://www.rfc-editor.org/rfc/rfc3526) group 5,
with your own keys. Each rung has these fields:

- `bits`: the length of `p` in bits.
- `group`: `own`, or the name of the published group.
- `p` and `g`: the group.
- `y`: the public key, y = g^x mod p.
- `c1` and `c2`: the ciphertext. It is hashed ElGamal: c1 = g^k mod p,
  and c2 = m XOR the first len(m) bytes of SHA-256(s), where s = c1^x
  mod p, written big-endian in as many bytes as p has.

The numbers are in hexadecimal. The plaintext m of each rung is a
flag, such as `FLAG-0024-...`, that only your ciphertext decrypts to.

You may use any programming language. The code below is in Python,
whose integers are large enough for all of this without libraries; in
other languages you may need a library for large integers.

## Tasks

1. **Trial and error.** Write a program that finds x from y by trying
   g^1, g^2, g^3, ... until it hits y. Decrypt the rung with the x you
   found. Solve as many rungs as you can, at least four. For each rung,
   measure the time and count the tries, and put both in a table, with
   the tries per second. How many tries do you expect on average on a
   rung, and how does that compare with what you measured? How does the
   number of tries change from one rung to the next? How does the time
   of a try change?
2. **Estimate.** Find the recommended length of `p` for this kind of
   group, in [NIST SP 800-57 Part
   1](https://doi.org/10.6028/NIST.SP.800-57pt1r5) (Table 2) or [BSI
   TR-02102-1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechGuidelines/TG02102/BSI-TR-02102-1.pdf?__blob=publicationFile),
   and say where you found it. Both give two lengths. In NIST's table,
   "L is the size of the public key, and N is the size of the private
   key" (its section 5.6.1.1); the public key is a number modulo `p`, so
   L is the length of `p`. BSI gives one length for `p` and one for q.
   Your private keys are drawn from 2, ..., q - 1, and q is one bit
   shorter than `p`, so they meet the second length whenever `p` meets
   the first. From your measurements, estimate how long trial and error
   would take for a `p` of 2048 bits and of the recommended length.
   What if your computer were 1000 times faster?
3. **A better algorithm.** Run the baby-step giant-step code below on
   the same rungs, and on as many larger ones as you can. Add its times
   to your table and redo the estimates of task 2. How do they change,
   and why? The recommendation pairs the length of `p` with a security
   level, a number of bits; compare that with your estimate for
   baby-step giant-step. What does the difference tell you?

```python
import math

def bsgs(p, g, y, q):
    """Return x with pow(g, x, p) == y, where g has order q, or None."""
    m = math.isqrt(q) + 1
    table = {}
    v = 1
    for j in range(m):            # baby steps: table[g**j] = j
        table.setdefault(v, j)
        v = v * g % p
    step = pow(g, -m, p)          # g**(-m)
    v = y
    for i in range(m):            # giant steps: v = y * g**(-i*m)
        if v in table:
            return i * m + table[v]
        v = v * step % p
    return None
```

Here q = (p - 1)/2. Section 3.6.2 of the course book, the [Handbook of
Applied Cryptography](https://cacr.uwaterloo.ca/hac/) (Algorithm 3.56),
explains how it works. Its table holds about √q numbers as long as p,
so watch your memory.

Before you answer the last questions of task 3, read section 3.6.5 of
the course book and section 16.2 of [Boneh and
Shoup](https://toc.cryptobook.us/).

On a quantum computer, Shor's algorithm computes discrete logarithms in
polynomial time (Boneh and Shoup, section 16.5); we come back to that
in the lecture on quantum computing.

## What to upload

A pdf with

- your table: the rungs, the tries, the time with trial and error, the
  tries per second and the time with baby-step giant-step;
- the flags that you found, as text, each on a line of its own (not
  only in a screenshot, and not in a comment: we look for them in the
  pdf);
- your estimates with your reasoning: your measured rate, the number of
  tries, and your source for the recommended length;
- your code, in the pdf or as separate files.

## Present

Show and explain your solution to a teaching assistant, in a lab
session or in a presentation slot booked in the Canvas calendar. Bring
your code, since the TA can ask you to run it.

**To pass (0.5 points):** at least four rungs solved with your own
trial-and-error program, with flags, tries and times; baby-step
giant-step run on the same rungs and at least one more; estimates for
both algorithms for a `p` of 2048 bits and of the recommended length,
and for a computer 1000 times faster, with your reasoning and your
source; and a presentation in which you run your code and explain it,
your table and your estimates correctly.

**High score.** We look for your flags in your submission and keep a
high-score list of how far up the ladder you got. It does not affect
your grade, and you may use any algorithm you like to climb further,
also existing discrete-logarithm tools or libraries. A program built on
such a library is fine; a classmate's solver is not, since the code that
you hand in and present must be your own work. A flag counts only in the
submission of the student whose ciphertext it came from. To be on the
list, write in your pdf a line of its own that starts with the words
`High-score alias:` followed by the alias that you want shown. If your
alias were Rungrunner, the line would be

```
High-score alias: Rungrunner
```

but choose one of your own. The list is shown to the whole course, so
choose an alias that is not your name. Without an alias you are not
listed.

**Individual work:** You may discuss, but you should do the work on your
own. Do not copy each other's code, results or flags. You may share the
computing, though: to climb further, for instance for the high score,
you may give your program and your challenge to other students who run
your program, unchanged, on their machines and give you back what it
found. This is optional: running everything on your own machine is just
as fine. The code, the measurements and the report stay your own, and a
flag counts only for the student whose challenge it came from. Say in
your report which program and which machine found each flag, so that the
TA can ask about it.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you write the trial-and-error search
and the decryption, make the measurements, find the recommended length,
and make the estimates and the reasoning yourself. This also holds for
code that you write to climb further for the high score. Turn AI code
completion (such as Copilot) off while you write the search, the
decryption and any code for the high score. You may let an AI write
general helpers, such as reading the JSON file or drawing a plot, and
you may ask it to explain ElGamal or baby-step giant-step.
If you are stuck, you may ask an AI for a hint, as you would ask a TA.
At the presentation you explain and run your solution without AI. See
[Use of generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If
you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-computational-hardness.md)
in your working folder; it tells the agent these rules. From a
terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-computational-hardness.md
```
