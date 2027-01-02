---
# GENERATED from ta/labs/authenticated-encryption/authenticated-encryption.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Mandatory: Authenticated encryption with a library'
regex: '^(Mandatory|Optional): Authenticated encryption with a library$'
due_at: '2027-03-01T18:00:00Z'
points_possible: 3.0
assignment_group: ^LAB1$
published: false
grading_type: letter_grade
grading_standard: ^P/F$
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: Solved and explained
  long_description: The code from the student's own challenge is right, all
    tasks are done and correct, with the predictions written before the runs,
    and the student can run the code and explain each result to a TA.
  ratings:
  - {description: Pass, points: 3}
  - {description: Not yet, points: 0}
use_rubric_for_grading: true
modules:
- module: '^Week 2 \('
  position: 14
---
*Overview:*
In this lab you use a crypto library for authenticated encryption with
AES-GCM. You find out what it protects you against and what it doesn't,
what a reused nonce costs, and how AES-GCM-SIV differs. You also get a
challenge of your own: twenty messages from a sender who made that
mistake. Then you choose nonces for a real system with the NIST standard.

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
The lectures on ciphers and on hash functions. From them you need to
know that

- counter mode makes a key stream from the key and a nonce, and XORs it
  with the message, and that GCM encrypts in this way;
- a nonce is a value that is used only once with the same key;
- a tag lets a receiver who has the key notice that a message was changed.

You can write short programs, also with bytes and XOR.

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
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/authenticated-encryption.md)
in your working folder; it tells the agent these rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/authenticated-encryption.md
```

**Predict first.** Before each run, write down what you expect to see.
Then run it, and explain every difference between your prediction and
the result. A wrong prediction is fine; the explanation is what counts.
The predictions are mostly for yourself, but hand them in: they are also
interesting for the teachers.

**Individual work.** You may discuss the lab with others, but do the
work on your own. Your challenge in task 2 is yours alone: don't share it,
its texts or the code that solves it.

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

   Each of (a)--(i) meets a new receiver. Send the other packets as
   usual. A receiver *detects* a change if it refuses at least one
   packet. Record what each receiver accepts and reads. Which of
   (a)--(i) does each receiver detect, and why?

   **Attack the payments.** Do this when your table is finished. Write a
   fourth receiver:

   - R4: as R2, but the receiver also checks the sequence numbers as R3
     does.

   Now let each receiver be a bank that carries out the payments it
   accepts, and add up what Bob gets. The three packets give him 600 SEK.
   Bob controls the network between the sender and the bank. Write his
   attack as a function that gets the three packets, but not the key, and
   returns the packets that reach the bank. It may change, copy, reorder
   and drop packets. Here too, each attack meets a new receiver, which
   runs once. For each of R1--R4, first write down whether you think that
   Bob can get more than 600 SEK. Then show an attack that does it, or
   explain why there is none.

   Finally, go back to your table. Which of (a)--(i) does R3 not detect,
   and what could the sender add so that it does?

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

   **Your own challenge.** Do this when you have done the pairs. Now you
   know none of the messages, but you have twenty of them. You get your
   challenge as the file `challenge.json`, attached to a comment on this
   assignment, and usually also by e-mail. It is the same file either way.
   We post an announcement when the challenges are there. If you have none
   after that, tell a TA.

   The file has these fields:

   - `algorithm`: AES-GCM with a 128-bit key, no associated data;
   - `nonce`: the nonce, which the sender used for all the messages;
   - `messages`: what pyca/cryptography returned for each message, in
     hexadecimal, like `c1` and `c2` above.

   All were encrypted with the same key. Each message is a piece of English
   text, exactly 100 ASCII characters long, and cut off at the end, often
   in the middle of a word. One of the texts contains a code that only you
   have, such as `FLAG-0007-0123456789abcdef`. The first number says which
   message it is in, counted from 1, and the last 16 digits are random.

   Before you begin, write down how many messages you think it takes to
   find the texts.

   (a) **Read.** Write a program that finds the texts and the code. Begin
       with one position: what do the twenty bytes at position 5 (counted
       from 0) have in common, and what do you know about the twenty
       characters there? The key stream has only 256 possible values for
       that byte. How to choose among them is for you to find. The program
       may get some positions wrong. Then all the texts are wrong there,
       and you can correct them by reading. In the code you can't see that
       a digit is wrong, so look at the other texts at those positions.
   (b) **Write.** Can the attacker also send a message that the receiver
       accepts? Try it with your own key, so that you can be both.
       Encrypt M1 with GCM. Write a function that gets the nonce, M1 and
       what the library returned, but not the key, and that makes a packet
       for M2 with the same nonce. Then decrypt the packet with the
       library. What happens? Explain it with what the attacker had and
       didn't have.
   (c) **How many messages?** Run your program from (a) on only the first
       2, 5, 10 and 15 messages of your challenge, and on all 20. How many
       of the 100 positions does it get right each time, compared with your
       final texts? Why do more messages help? In one of the captured pairs
       two messages were enough. What is different here?

3. **Choose nonces.** 1000 sensors share one AES-GCM key, and each sends
   one message per second. Use [NIST SP
   800-38D](https://doi.org/10.6028/NIST.SP.800-38D), sections 8 and 9.1,
   and appendix A, and [RFC 8452](https://www.rfc-editor.org/rfc/rfc8452),
   section 9. Answer each question in a few sentences. The standard
   calls the nonce *IV*. The *hash subkey* is a value that GCM computes
   from the key and uses to make the tags.

   (a) With random 96-bit nonces, after how long do you reach the limit
       in section 8.3, and what must you do then?
   (b) With the deterministic construction, what goes in the fixed field
       and the invocation field, and what must a sensor keep when it
       loses power?
   (c) When you tried to write a message in task 2, the attacker had seen
       one message under the nonce. What does appendix A say about an
       attacker who has seen two or more? So what does a reused nonce cost
       in GCM, more than that messages can be read?
   (d) A colleague says: "Let's use AES-GCM-SIV with a fixed nonce, then
       we need no counter." What do you answer?
   (e) Now choose yourself: which mode and which nonces do you want for
       these sensors, and why? Say what your choice asks of a sensor that
       loses power, and when the key must be changed.

## What to upload

A PDF with one table for getting started and one for each of tasks 1
and 2: a row per case, with your prediction, the result of your run and
a one-line explanation. In task 1 a case is one of (a)--(i), with the
three receivers in the same row; in task 2 it is one comparison in one
mode. Below each table, explain any difference between
prediction and result that one line can't. For the payments: what you
expected, your attacks, what Bob got from each receiver, and why, and
your answer about what R3 doesn't detect. For the
captured pairs: what you found out, and how. For your own challenge: the
code, written out as text and not as a picture, how your program chooses
the key stream, which positions you corrected by hand, what happened to
your own packet and why, and the numbers from (c). Then your answers to
task 3.
If an AI helped you, write what help you got.
Add your code, in the PDF or as a zip file. During the presentation you
should be able to run your code, since the TA may ask you to.

**To pass:** you have solved your own challenge, all tasks are done and
correct, with the predictions written before the runs, and you can run
your code and explain each result when you present it to a TA, in a lab
session or in a presentation slot booked in the Canvas calendar.

**Grade:** this lab is mandatory and is graded P or F. If Canvas shows
points for it, they only stand for P: they don't count towards a higher
grade.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you predict, run and explain the
effects yourself, and find out from the library's documentation and the
standards how to use the modes. Your predictions, your code for the
experiments and your explanations must be your own, not written by AI
or by someone else, and AI code completion (such as Copilot) must be
turned off for that code. That includes the code that chooses the key
stream in your own challenge. Before you have predicted and run an
experiment, don't ask an AI anything about its effect. The attack on
the payments, the captured pairs and your own challenge are experiments
too: don't give an AI your challenge, and don't ask it how to solve one
like it. After the run,
you may let an AI quiz you on your results, and ask it about the
library's interface and about the modes in general, but not to explain
your results: the explanations in your report are your own.
If you are stuck on the library or the standards, you may ask an AI for a
hint. If you are stuck on the payments, the captured pairs or your own
challenge, ask a TA and not an AI. At the
presentation you explain and run your solution without AI. See [Use of
generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/authenticated-encryption.md)
in your working folder; it tells the agent these rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/authenticated-encryption.md
```
