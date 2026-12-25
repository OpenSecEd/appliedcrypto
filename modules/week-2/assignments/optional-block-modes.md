---
name: 'Optional: Block modes with a library'
regex: ^Optional:\ Block\ modes\ with\ a\ library$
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
Use a crypto library to encrypt the same message with AES in four modes:
ECB, CBC, CTR and GCM. Then see what happens when an IV or nonce is
reused, and when someone changes a bit of the ciphertext.

**Predict first.** Before each run, write down what you expect to see.
Then run it, and explain every difference between your prediction and
the result. A wrong prediction is fine; the explanation is what counts.

## Library calls you may use

Use a maintained library for AES and the modes. Do not implement a mode
yourself. In Python we suggest
[pyca/cryptography](https://cryptography.io/):

- `Cipher(algorithms.AES(key), modes.ECB())`, and likewise `modes.CBC(iv)`
  and `modes.CTR(nonce)`, with their `encryptor()` and `decryptor()`;
- `AESGCM(key)` with `encrypt` and `decrypt`;
- `padding.PKCS7(128)` for padding in ECB and CBC;
- `os.urandom` for keys, IVs and nonces.

Another language is fine if its library has these four modes. Everything
else (XOR, comparing blocks, flipping bits) is your own code. Find out
from the library's documentation how long the IV or nonce is in each
mode, and where the GCM tag ends up.

## The messages

Use one random 128-bit key for the whole lab, and these messages (ASCII):

```
M  = ATTACK AT DAWN!!ATTACK AT DAWN!!PAY BOB 100 SEK
M1 = ATTACK AT DAWN!!PAY BOB 100 SEK
M2 = ATTACK AT DAWN!!PAY EVE 900 SEK
```

Bytes are counted from 0. "The ciphertext" means the encrypted message
only, not the IV, nonce or tag.

## Tasks

1. **Only the mode changes.** Encrypt M in ECB, CBC, CTR and GCM, with
   a fresh IV or nonce where the mode has one. For each mode, record:
   how many bytes you must send in total (and what they are), and
   whether ciphertext blocks 0 and 1 are equal. Then encrypt M once
   more in each mode, with a new IV or nonce where the mode has one.
   Are the two ciphertexts equal?
2. **Only the reuse of the IV or nonce changes.** In CBC, CTR and GCM,
   encrypt M1 and M2, first with two different IVs or nonces, then with
   the same one for both. Each time, compare the XOR of the two
   ciphertexts with M1 XOR M2, and see which ciphertext blocks are equal.
   When the IV or nonce was reused: can you get M2 from the two ciphertexts and
   M1, without the key?
3. **Only the mode changes, the tampering stays the same.** Encrypt M in
   each of the four modes. Flip the lowest bit of ciphertext byte 20 and
   decrypt with the same key and IV or nonce. Which bytes of the
   plaintext changed? Then, in CTR and without the key, change the
   ciphertext so that the receiver reads `900` instead of `100`. Try the
   same in GCM.
4. **Choose.** You send messages over a network. Which of the four modes
   would you use, and what must your program guarantee about the nonce?
   In task 2, what did GCM protect you against, and what
   not? Read section 8 and
   appendix A of [NIST SP
   800-38D](https://doi.org/10.6028/NIST.SP.800-38D) and say what more is
   lost there. Answer in a few sentences.

## What to upload

A pdf with, for each of tasks 1--3, your prediction, the output of your
run and your explanation, and your answer to task 4. Add your code, in
the pdf or as a zip file. During the presentation you should be able to
run your code, since the TA may ask you to.

**To pass (0.5 points):** all four tasks done, with the predictions
written before the runs, and you can run your code and explain each
result correctly when you present it to a TA, in a lab session or in a
presentation slot booked in the Canvas calendar.

You can do this lab even if you have done the Cryptopals sets. They
implement CBC and CTR by hand; here you use a library, compare the modes
and meet authenticated encryption (GCM).

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you predict, run and explain the
effects of the modes yourself, and find out from the library's
documentation how to use them. Your predictions, your code for the
experiments and your explanations must be your own, not written by AI.
You may ask an AI to explain the modes in general, but not the effects
that the tasks ask you to predict before you have predicted and run
them. You may also ask it to explain an error message from the
library. If you are stuck, you may ask an AI for a hint, as you would
ask a TA. At the presentation you explain and run your solution
without AI. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-block-modes.md)
in your working folder; it tells the agent these rules. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-block-modes.md
```
