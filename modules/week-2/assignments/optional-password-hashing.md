---
# GENERATED from ta/labs/password-hashing/password-hashing.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Optional: Password hashing'
regex: '^Optional: Password hashing$'
due_at: '2027-03-01T18:00:00Z'
points_possible: 1
assignment_group: ^LAB1$
published: false
grading_type: points
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: 'Attack: measure, recover and explain'
  long_description: >-
    From the measured per-guess cost, the student predicts which of the
    shared set's hashes and files are reachable, recovers the passwords in
    both tables and at least three of the seven in hashes.json, explains why
    the two tables take different amounts of work, decrypts at least one of
    the three files (their own program for the cheap entries), and explains
    each result and each out-of-reach estimate. Predictions are written
    before the runs. Computer time in task 2 may be divided with others, but
    the student has done every task and answers for every result.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      Both tables recovered, with the difference in work explained; at least
      three of the seven hashes recovered and one file decrypted; with
      predictions made first and each result and out-of-reach estimate
      explained correctly at the presentation.
    points: 0.5
  - description: Fail
    long_description: >-
      A table not recovered or the difference not explained; or fewer than
      three of the seven hashes or no file; or no prediction/estimate; or the
      student cannot explain a result or show how to compute it.
    points: 0
- description: 'Defend: choose and justify parameters'
  long_description: >-
    From their own measurements, the student chooses cost parameters for one
    password hashing scheme that keep a single check within a stated
    per-login budget, and explains for each parameter how raising it changes
    the attacker's cost per guess, including which parameter custom hardware
    can least amortise.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      Parameters chosen from the student's own measurements for the budget,
      with a correct per-parameter account of the effect on attacker cost
      per guess and why memory resists custom hardware.
    points: 0.5
  - description: Fail
    long_description: >-
      No budget-based choice, or the per-parameter effect on attacker cost is
      wrong or missing.
    points: 0
use_rubric_for_grading: true
modules:
- module: '^Week 2 \('
  position: 16
---
*Overview:*
In this lab you are the attacker, then the defender. You measure what one
password guess costs, attack one table of password hashes with salts and one
without, decide which of a shared set of hashes and encrypted files you can
break, recover and decrypt as many as you can, and then choose how a server
should store passwords so that an attacker's cost per guess is as high as a
login budget allows.

*Learning objectives:*
After this lab, you should be able to:

- measure what one password guess costs under a fast salted hash and under a
  slow, memory-hard function, and use it to estimate the work that a set of
  guesses takes;
- compare the work it takes to recover the passwords in a table of unsalted
  hashes and in a table of salted ones, and explain the difference;
- decide which of a set of salted hashes and password-encrypted files are
  within reach of a guessing attack, recover and decrypt those that are, and
  say why the rest are not;
- choose the cost parameters of a password hashing scheme for a per-login
  time budget, and explain how each parameter changes an attacker's cost per
  guess.

*Prerequisites:*
The hash and applied-hash lectures: what a salt does, and why a password
hash is deliberately slow. Any programming language is fine.

*Reading:*
To start, the documentation of the hash and key-derivation functions in
your language (for example Python's
[hashlib](https://docs.python.org/3/library/hashlib.html), the
[argon2-cffi](https://argon2-cffi.readthedocs.io/) package, and your
library's AES-GCM), and
[Boneh--Shoup](https://toc.cryptobook.us/) sections 18.3 and 18.4 (offline
guessing, salting, slow hashing). The standards for the schemes and their
parameters you need only for the defender's part; they are linked there.

## Introduction

This is how you work in the whole lab.

**Set up your AI agent first.** The rules for what an AI may help you
with are under *Use of AI* below.
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-password-hashing.md)
in your working folder; it tells the agent these rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/optional-password-hashing.md
```

**Predict first.** Before you measure, write down what you expect one guess
to cost for a fast hash and for a slow one. Before you attack, write down
which entries you expect to reach and which you do not, and why. Then
measure, then attack, and explain every difference between what you
expected and what you found. A wrong prediction is fine; the explanation is
what counts. The predictions are mostly for yourself, but hand them in: they
are also interesting for the teachers.

**Your own program first.** Make your own small program to recover the
cheapest entries, from an algorithm that you can explain. AI may write the
code for it, but not suggest the algorithm (see *Use of AI* below). After
those, you may use an existing password-cracking tool. Any programming
language.

**Divide only the computing.** You may discuss the lab with others, also
algorithms for the guessing: which guesses to make, in which order, and
whether one algorithm is faster than another. The search in task 2 takes
computer time, and you may divide that time too: agree on an algorithm, let
each of you search a part of the guesses, and share the passwords you find.
Share only passwords, not programs or the tokens in the files: check every
password you get yourself, and decrypt the files yourself.

Nothing else may be divided. Each of you does all the tasks: your own
predictions, made before you share any results, your own programs or tool
commands, which can search for every password you report, your own
measurements, choice of parameters and report. You are accountable for
everything you hand in, and "someone else did that" is never an answer. Say
in the report with whom you divided the computing.

## The set

The set is
[on GitHub](https://github.com/OpenSecEd/appliedcrypto/tree/master/modules/week-2/password-set).
To get it from a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
set=$url/modules/week-2/password-set
curl -f --create-dirs \
  -o "password-set/#1.json" "$set/{unsalted,salted,hashes}.json" \
  -o "password-set/files/#1.json" "$set/files/{F1,F2,F3}.json" \
  -o password-set/eff_large_wordlist.txt "$set/eff_large_wordlist.txt"
```

It has these files, with all bytes written in hex:

- `unsalted.json` and `salted.json`, two tables with 1000 password hashes
  each. Each entry has an `id`, a `scheme` and a `digest_hex`. For `sha256`,
  `digest_hex` is SHA-256 over the password alone. The entries in
  `salted.json` also have a `salt_hex`, and use `sha256_salt` as below.
- `hashes.json`, a list of seven salted password hashes. Each entry has an
  `id`, a `scheme` and a `salt_hex`. For `sha256_salt`, `digest_hex` is
  SHA-256 over the salt followed by the password. For `argon2id`, `hash_hex`
  is the raw output with the parameters `m_cost_kib`, `t_cost`, `p_cost` and
  `key_len`.
- `files/`, encrypted files. The key is derived from the password with
  `argon2id`, with the parameters and the `salt_hex` in the file. The
  contents are encrypted with AES-256-GCM, with `nonce_hex` and without
  associated data. `ciphertext_hex` ends with the 16-byte tag, so a wrong
  password gives an authentication error.
- `eff_large_wordlist.txt`, the published word list the passwords were
  drawn from: a number, a tab and a word on each line.

Every password is UTF-8 with no trailing newline. They were made like this:
some are a single word chosen at random from the word list; some are two
such words joined with nothing between them; some have 8 characters and
follow an older kind of password policy: at least one upper-case letter
(A--Z), one lower-case letter (a--z), one digit and one special character,
which is any of the other 32 printable ASCII characters except space. Of
those that follow the policy, some are random characters, and some are made
from a word in the list, in the way people often do when a policy demands
it. In the two tables, every password is a single word. Nothing else is
given about the other hashes and files.

## Tasks

**Getting started: measure one guess.** Hash a short test password under a
fast hash (for example SHA-256 with a salt) and under a tunable,
memory-hard password hashing scheme (for example Argon2id) across a small
range of the scheme's cost parameter. Record the wall-clock time of one
hash in each case. Predict the ratio between a fast guess and a slow one
before you measure it.

1. **Attack two tables.** Look at `unsalted.json` and `salted.json` before
   you compute anything: what can you already say about the passwords in
   each? Then predict, for each table, how many hash computations and how
   much time it takes to recover every password. Make your own program for
   each table, with as few hash computations as you can, and recover the
   passwords. Report the number of hash computations and the time for each
   table, and explain the difference. How would the numbers change if each
   table had ten times as many entries? Which part of the work could you
   have done before you got the tables?

2. **Attack the rest of the set.** Using the per-guess costs you measured,
   first predict which of the hashes in `hashes.json` and the files in
   `files/` you can reach and which you cannot, and why. Then recover as
   many passwords and decrypt as many files as you can, making your own
   program for the cheapest entries and using a tool after that if you wish.
   For every entry you do not reach, estimate how long it would take, for
   each kind of password it can still have: the number of guesses times the
   cost per guess. Is it out of reach for everyone, or only for your
   computer? Report, per entry: your prediction, what you recovered (the
   password, or the token inside a decrypted file) or that you did not, and
   a one-line reason. Do not attack anything outside this set.

3. **Choose parameters as the defender.** A login server may spend a fixed
   time --- say 100 ms --- checking one password without the login feeling
   slow. From *your own* measurements, choose the cost parameters of one
   password hashing scheme so that a single check lands near that budget.
   Then, for each parameter of that scheme, explain what happens to the cost
   an attacker pays *per guess* when you raise it, and say which parameter an
   attacker with a GPU or ASIC farm would least like you to raise, and why.
   Use [NIST SP 800-63B-4](https://doi.org/10.6028/NIST.SP.800-63B-4)
   (§3.1.1.2), [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106) (Argon2),
   [RFC 7914](https://www.rfc-editor.org/rfc/rfc7914) (scrypt) and
   [RFC 8018](https://www.rfc-editor.org/rfc/rfc8018) (PBKDF2) for how the
   schemes and their parameters are defined.

## What to upload

A PDF with: your getting-started predictions and measurements; for the two
tables, your predictions, the number of hash computations, the times and
your explanation; a table for the rest of the attack with one row per entry
(your prediction, what you recovered --- a password, or the token inside a
file you decrypted --- or your estimate and for whom it is out of reach, and
a one-line reason); and your defender's choice with the per-parameter
account. Describe your algorithms in your own words, and add your code, in
the PDF or as a zip. During the presentation you should be able to run your
recovery program and your measurement, since the TA may ask you to.

**Two parts.** The lab has two parts, the attack (tasks 1 and 2) and the
defence (task 3). Each part is graded on its own.

**To pass.** For the attack: recover the passwords in both tables, at least
three of the seven in `hashes.json`, and decrypt at least one of the three
files, with your predictions written before the runs, and explain each
result and each out-of-reach estimate when you present. Passwords from task
2 count also when you divided the computing with others, if you can show
with your own program or tool command how to find them, and explain it. For
the defence: choose cost parameters for the stated budget and give a
correct, per-parameter account of the effect on an attacker's cost per
guess. You present both to a TA, in a lab session or a presentation slot
booked in the Canvas calendar, and you can run your recovery program and
your measurement there.

**Scope.** The hashes and files were made for this lab. Use these methods
only on them. Do not use them on anyone else's
passwords, accounts or systems: that is outside this course, and you are not
authorised to.

**Points:** this lab gives 1 point, 0.5 for the attack and 0.5 for the
defence. Each Cryptopals set gives 0.5 points of its own.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that *you* measure the costs, plan and carry
out the attack, and choose and justify the defender's parameters. So the
algorithms must come from you and those you discuss them with, not from AI:
which guesses to make, in which order, and how to save work. When you have
described an algorithm in your own words, you may use AI to implement it,
and the same goes for your measurement and the decryption of the files.
Don't ask AI to suggest an algorithm or to make yours faster. Turn off AI
code completion (such as Copilot) until you have described the algorithm,
since it may suggest one. Mark the code that AI wrote; you must be able to
explain all of it. Your predictions, your parameter choice and your
explanations must be your own, not written by AI or by someone else.

Before you have predicted and run a measurement or an attack, don't ask an
AI anything about its result --- not the cost of a guess, how the two tables
compare, which entries are reachable, or anything about the set. After a
run, you may let an AI quiz you on your results, and ask it about the hash
and key-derivation functions and the file format in general, but not to
explain your results: the explanations in your report are your own. If you
are stuck, you may ask an AI for a hint, as you would ask a TA, but not for
an algorithm. At the presentation you explain and run your solution without
AI. See [Use of generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-password-hashing.md)
in your working folder; it tells the agent these rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/optional-password-hashing.md
```
