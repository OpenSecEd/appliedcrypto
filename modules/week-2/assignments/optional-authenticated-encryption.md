---
# GENERATED from ta/labs/authenticated-encryption/authenticated-encryption.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Optional: Authenticated encryption with a library'
regex: '^Optional: Authenticated encryption with a library$'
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
  position: 14
---
*Overview:*
In this lab you use a crypto library for authenticated encryption with
AES-GCM. You find out what it protects you against and what it doesn't,
what a reused nonce costs, and how AES-GCM-SIV differs. Then you choose
nonces for a real system with the NIST standard.

*Learning objectives:*
After this lab, you should be able to:

- use a library's authenticated encryption correctly, with the help of its
  documentation;
- explain which changes to the traffic AES-GCM detects and which it doesn't,
  and what the application can do about the rest;
- explain what a reused nonce costs in AES-GCM and in AES-GCM-SIV;
- choose a mode and a way to construct nonces for a given system, and
  justify the choice from the standards.

*Prerequisites:*
Cryptopals sets 1--3: AES in ECB mode (set 1, challenge 7), CBC mode and
padding (set 2, challenges 9 and 10), and CTR mode and what a reused
nonce does to it (set 3, challenges 18--20). Do those sets first, if
you haven't.

*Reading:*
Before you start, the documentation of your library's authenticated
encryption, for instance that of
[pyca/cryptography](https://cryptography.io/en/latest/hazmat/primitives/aead/).
For task 3, and not before you have done tasks 1 and 2:

- [NIST SP 800-38D](https://doi.org/10.6028/NIST.SP.800-38D), sections 8
  and 9.1, and appendix A;
- [RFC 8452](https://www.rfc-editor.org/rfc/rfc8452) (AES-GCM-SIV),
  section 9.

## Introduction

This is how you work in the whole lab.

**Set up your AI agent first.** The rules for what an AI may help you
with are under *Use of AI* below.
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-authenticated-encryption.md)
in your working folder; it tells the agent these rules. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-authenticated-encryption.md
```

**Predict first.** Before each run, write down what you expect to see.
Then run it, and explain every difference between your prediction and
the result. A wrong prediction is fine; the explanation is what counts.
The predictions are mostly for yourself, but hand them in: they are also
interesting for the teachers.

**Individual work.** You may discuss the lab with others, but do the
work on your own.

## Library calls you may use

Use a maintained library for AES-GCM and AES-GCM-SIV. Do not implement
a mode yourself. Any programming language is fine; the examples here are
in Python, with pyca/cryptography, version 42 or later:

- `AESGCM(key)` and `AESGCMSIV(key)`, with `encrypt` and `decrypt`;
- `os.urandom` for keys and nonces.

If your library has no AES-GCM-SIV, do the GCM-SIV parts (in getting
started and task 2) in Python. Everything else (packets, XOR,
comparisons, the receiver's checks) is your own code. Find out from the
library's documentation how long the nonce is, where the tag ends up,
how to pass associated data, and how a failed check is reported.

## The messages

Use one random 128-bit key for the whole lab, and these messages (ASCII):

```
M  = ATTACK AT DAWN!!ATTACK AT DAWN!!PAY BOB 100 SEK
M1 = ATTACK AT DAWN!!PAY BOB 100 SEK
M2 = ATTACK AT DAWN!!PAY EVE 900 SEK
```

In task 1 the sender sends three packets. Each packet is a fresh nonce,
a header sent in clear, and the ciphertext with its tag. The headers are
`to:bob;seq:1`, `to:bob;seq:2` and `to:bob;seq:3`, and the messages
`PAY BOB 100 SEK`, `PAY BOB 200 SEK` and `PAY BOB 300 SEK`.

## Tasks

**Getting started.** Encrypt M with GCM and with GCM-SIV, with a fresh
nonce. For each, record how many bytes you must send in total and what
they are.

1. **What does GCM protect you against?** Write three receivers that
   decrypt with the library:

   - R1: the sender passes the header as associated data, and the
     receiver only calls the library's decrypt;
   - R2: the sender sends the header in clear but doesn't pass it as
     associated data, and the receiver only calls decrypt;
   - R3: as R1, but the receiver also checks the sequence number: it
     must be 1 in the first packet that the receiver accepts, and then
     one more than in the last packet it accepted.

   As the attacker, do each of the following against each receiver:

   (a) flip a bit of the ciphertext of packet 1;
   (b) change the header of packet 1 to `to:bob;seq:9`;
   (c) put the header of packet 2 on packet 1;
   (d) cut off the last byte of packet 1;
   (e) change the nonce of packet 1;
   (f) send packet 1 twice;
   (g) send packet 2 before packet 1;
   (h) drop packet 2;
   (i) drop packet 3.

   Record what each receiver accepts and reads. Which of (a)--(i) does
   each receiver detect, and why?

   **Attack the payments.** Do this when your table is finished. Write a
   fourth receiver:

   - R4: as R2, but the receiver also checks the sequence numbers as R3
     does.

   Now let each receiver be a bank that carries out the payments it
   accepts, and add up what Bob gets. The three packets give him 600 SEK.
   Bob controls the network between the sender and the bank. Write his
   attack as a function that gets the three packets, but not the key, and
   returns the packets that reach the bank. It may change, copy, reorder
   and drop packets. Each attack meets a new receiver, which runs once.
   For each of R1--R4, first write down whether you
   think that Bob can get more than 600 SEK. Then show an attack that
   does it, or explain why there is none.

2. **Nonce reuse: GCM against GCM-SIV.** In each of the two modes,
   encrypt M1 and M2 with the same nonce. Compare the XOR of the two
   ciphertexts with M1 XOR M2. What can you learn about M2 from the
   ciphertexts and M1? Then encrypt M1 twice with the same nonce, and
   twice with different nonces. Are the ciphertexts equal?

   **Two captured pairs.** Do this when you have done the rest of this
   task. In each pair below, two messages were encrypted with the same
   key and nonce, without associated data. One pair was encrypted with
   GCM and the other with GCM-SIV. The first message in each pair is
   `PAY BOB 100 SEK`, and the second is secret. `c1` and `c2` are what
   pyca/cryptography returned for them, in hexadecimal. Find out as much
   as you can about each second message. Which pair was encrypted with
   GCM, and how do you know?

   ```
   A nonce = de6214cd8835d5310d1b2254
   A c1 = 50202b888d9b564b38790efcc9e248ea0112fe70694ea98ee4a4352e5d00cd
   A c2 = b1e469e320edc0f801696ba558597d548d5f605ff17697d2a10712925ee0f0
   B nonce = 8196ca83a1bdf393dd3ab98a
   B c1 = c5db700d8158863a899cc4a2d00d553f1fe49edf2e680a375f8ea9050f4328
   B c2 = c5db700d8a53853a8c9bc1a2d00d55c6c479da312f5450c2332a9338181605
   ```

3. **Choose nonces.** 1000 sensors share one AES-GCM key, and each sends
   one message per second. Use [NIST SP
   800-38D](https://doi.org/10.6028/NIST.SP.800-38D), sections 8 and 9.1,
   and appendix A, and [RFC 8452](https://www.rfc-editor.org/rfc/rfc8452),
   section 9. Answer each question in a few sentences.

   (a) With random 96-bit nonces, after how long do you reach the limit
       in section 8.3, and what must you do then?
   (b) With the deterministic construction, what goes in the fixed field
       and the invocation field, and what must a sensor keep when it
       loses power?
   (c) What more than what you saw in task 2 does a reused nonce cost in
       GCM?
   (d) A colleague says: "Let's use AES-GCM-SIV with a fixed nonce, then
       we need no counter." What do you answer?

## What to upload

A PDF with one table for getting started and one for each of tasks 1
and 2: a row per case, with your prediction, the result of your run and
a one-line explanation. Below each table, explain any difference between
prediction and result that one line can't. For the payments: what you
expected, your attacks, what Bob got from each receiver, and why. For the
captured pairs: what you found out, and how. Then your answers to task 3.
Add your code, in the PDF or as a zip file. During the presentation you
should be able to run your code, since the TA may ask you to.

**To pass:** all tasks done, with the predictions written
before the runs, and you can run your code and explain each result
correctly when you present it to a TA, in a lab session or in a
presentation slot booked in the Canvas calendar.

Where a task touches a Cryptopals challenge, it builds on it: task 2 uses
the effect of a reused nonce from set 3 as the baseline for GCM-SIV,
and in task 3(c) you read about the attack that set 8 has you implement
(challenge 63).

**Points:** this lab gives 0.5 points, and each Cryptopals set gives 0.5
points of its own. You get points for both.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you predict, run and explain the
effects yourself, and find out from the library's documentation and the
standards how to use the modes. Your predictions, your code for the
experiments and your explanations must be your own, not written by AI
or by someone else, and AI code completion (such as Copilot) must be
turned off for that code. Before you have predicted and run an
experiment, don't ask an AI anything about its effect. The attack on
the payments and the captured pairs are experiments too. After the run,
you may let an AI quiz you on your results, and ask it about the
library's interface and about the modes in general, but not to explain
your results: the explanations in your report are your own. If you are
stuck, you may ask an AI for a hint, as you would ask a TA. At the
presentation you explain and run your solution without AI. See [Use of
generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-authenticated-encryption.md)
in your working folder; it tells the agent these rules. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-authenticated-encryption.md
```
