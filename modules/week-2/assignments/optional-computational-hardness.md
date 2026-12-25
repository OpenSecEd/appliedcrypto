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
estimate it for real ones.

**Your challenge.** You get your challenge as a file `challenge.json`,
attached to a comment on this assignment. (If the comment has the JSON
as text instead, save that part as `challenge.json`.) It holds a ladder
of ElGamal public keys and ciphertexts. The private keys are 8, 12,
16, ..., 128 bits long, in the group ffdhe3072 from [RFC
7919](https://www.rfc-editor.org/rfc/rfc7919), with a prime `p` of 3072
bits and the generator `g` = 2. At 24 bits there are two more rungs,
in ffdhe2048 and ffdhe4096, groups of the same RFC with a smaller and a
larger `p`. The three 24-bit rungs have the same private key, so only
`p` differs between them. Under `groups` the file gives
`p` and `g` of each group. Each rung of the ladder has these fields:

- `group`: the name of the group of the rung.
- `bits`: the length n of the private key x, so 2^(n-1) <= x < 2^n.
- `y`: the public key, y = g^x mod p.
- `c1` and `c2`: the ciphertext. It is hashed ElGamal: c1 = g^k mod p,
  and c2 = m XOR SHA-256(s), where s = c1^x mod p, written big-endian
  in as many bytes as p has (256, 384 or 512).

The numbers are in hexadecimal. The plaintext m of each rung is a
flag, such as `FLAG-024-...`, that only your ciphertext decrypts to.
Python's integers are large enough for all of this; you need no
libraries.

## Tasks

1. **Trial and error.** Write a program that finds x from y by trying
   g^1, g^2, g^3, ... until it hits y. Decrypt the rung with the x you
   found. Solve as many rungs as you can, at least four, and measure the
   time of each, including the three rungs of 24 bits. Put the times in
   a table. How does the time change from one rung to the next? How
   does it change between the three 24-bit rungs? What matters more for
   the time, the length of x or the length of p?
2. **Estimate.** Find the recommended length of the private key for
   this kind of group, in [NIST SP 800-57 Part
   1](https://doi.org/10.6028/NIST.SP.800-57pt1r5) (Table 2), [BSI
   TR-02102-1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechGuidelines/TG02102/BSI-TR-02102-1.pdf?__blob=publicationFile)
   or RFC 7919, and say where you found it. From your measurements,
   estimate how long trial and error would take for that length, and for
   a key chosen from the whole group (about 3071 bits). What if your
   computer were 1000 times faster?
3. **A better algorithm.** Run the baby-step giant-step code below on
   the same rungs, and on as many larger ones as you can. Add its times
   to your table and redo the estimates of task 2. How do they change,
   and why? What does that tell you about the recommended length that
   you found in task 2?

```python
import math

def bsgs(p, g, y, n):
    """Return x < 2**n with pow(g, x, p) == y, or None."""
    m = math.isqrt(2**n) + 1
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

Section 3.6.2 of the course book, the [Handbook of Applied
Cryptography](https://cacr.uwaterloo.ca/hac/) (Algorithm 3.56),
explains how it works. Its table holds about 2^(n/2) numbers as long
as p, so watch your memory.

Your estimates hold for these two algorithms, which work in any group.
For groups modulo a prime, as here, there are also algorithms that use
the structure of the numbers modulo p: index calculus (course book,
section 3.6.5) and the general number field sieve, the fastest known
([Boneh and Shoup](https://toc.cryptobook.us/), section 16.2). Their
time depends on the length of p, not of x. That is why the
recommendations give a length for p as well as for the key, and both
must be long enough. On a quantum computer, Shor's algorithm computes
discrete logarithms in polynomial time (Boneh and Shoup, section 16.5);
we come back to that in the lecture on quantum computing.

## What to upload

A pdf with

- your table: the rungs, the time with trial and error and the time
  with baby-step giant-step;
- the flags that you found, as text, each on a line of its own (not
  only in a screenshot, and not in a comment: we look for them in the
  pdf);
- your estimates with your reasoning: your measured rate, the number of
  tries, which length counts, and your source for the recommended length;
- your code, in the pdf or as separate files.

**To pass (0.5 points):** at least four rungs and the three 24-bit
rungs solved with your own trial-and-error program, with flags and
times; baby-step giant-step run on the same rungs and at least one
more; and estimates for both algorithms for the recommended length, for
a key from the whole group and for a computer 1000 times faster, with
your reasoning and your source.

**High score.** We look for your flags in your submission and keep a
high-score list of how far up the ladder you got. It does not affect
your grade, and you may use any algorithm you like to climb further. A
flag counts only in the submission of the student whose ciphertext it
came from. To be on the list, write in your pdf, on a line of its own,

```
High-score alias: <your alias>
```

with the alias that you want shown. The list is shown to the whole
course, so choose an alias that is not your name. Without an alias you
are not listed.

**Rules:** Do not share code, challenges or flags. You may discuss the
problem in general with others.

**Deadline:** the deadline is recommended, not enforced. You can also
submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you write the trial-and-error search
and the decryption, make the measurements, find the recommended length,
and make the estimates and the reasoning yourself. This also holds for
code that you write to climb further for the high score. You may let
an AI write general helpers, such as reading the JSON file or drawing
a plot, and you may ask it to
explain ElGamal or baby-step giant-step. If you are stuck, you may ask
an AI for a hint, as you would ask a TA. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-computational-hardness.md)
in your working folder; it tells the agent these rules. From a
terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-computational-hardness.md
```
