---
title: 'Reading instructions: Boneh and Shoup'
regex: ^Reading\ instructions:\ Boneh\ and\ Shoup$
published: false
front_page: false
editing_roles: teachers
modules:
- module: ^Course\ overview$
  position: 4
---
The main literature of the course is still the [Handbook of Applied
Cryptography](https://cacr.uwaterloo.ca/hac/){target="_blank"} (HAC) by
Menezes, van Oorschot and Vanstone, and the HAC readings in the modules
stay as they are. This page is for reading the same topics in a second
book, beside HAC: Dan Boneh and Victor Shoup, [A Graduate Course in
Applied
Cryptography](https://crypto.stanford.edu/~dabo/cryptobook/BonehShoup_0_6.pdf){target="_blank"},
version 0.6, January 2023. It is free to read, and the lecture notes
often refer to it. Like the book itself, this reading is recommended but
not mandatory.

For each lecture, the page says what to read in Boneh and Shoup before
and after it, and under *In HAC* which HAC reading in the modules covers
the same thing. The lecture notes cite both books; where they cite HAC
for something that is not in that week's HAC reading, *In HAC* says that
too.

All section numbers, titles and page numbers on this page are for version
0.6. The page numbers are the ones printed in the book, not the page
numbers of the PDF file.

Each item on the page is marked:

- **Read**: read it carefully. It is the book's version of something that
  the lecture does. Each lecture says about how many pages that is, so
  that you can plan.
- **Read again**: you read it for an earlier lecture; look at it again.
- **Skim**: look at it to see what is there. Read the definitions, the
  statements of the theorems, and the examples.
- **Not needed for this lecture**: you can leave it for now. If a later
  lecture uses it, that is said.

Anything that the page doesn't mention, you can skip.

If a lecture has a quiz (*INL1Quiz*), take it before you read anything for
that lecture, also what is listed under *Before the lecture*. The first
attempt shows what you already know, so that you know what to look for in
the lecture and in the reading.

The book is written for a graduate course, and it proves much more than we
do. You need its definitions and the statements of its main theorems, not
every proof. How to use the book together with the notes is at the end of
this page.

Two chapters are missing in version 0.6. Chapter 1, *Introduction*, and
Chapter 17, *Post-quantum cryptography from lattices*, are in the table of
contents but have no text.

## Week 1

### Lecture: Introduction

The book has no introduction chapter in version 0.6, so the lecture notes
are your main text here. Read: about 13 pages.

Before the lecture:

- **Skim** the Preface, in particular *Intended audience and how to use
  this book* (pp. ii–iii). It says how the book is organised, and that you
  can skip the detailed proofs on a first reading.

After the lecture:

- **Read** 2.1.1 *Definition of a Shannon cipher* (p. 4) and 2.1.2
  *Perfect security* (p. 7). On p. 8, look at what the book assumes that
  the adversary knows: the encryption algorithm, and how the key is
  chosen, but not the key. That is the assumption the lecture starts from.
  Theorem 2.2 (p. 9) proves that the one-time pad is perfectly secure,
  for messages of any length; the lecture's cipher for one answer, with a
  coin as the key, is the case of one bit.
- **Read** 2.2.2 *Definition of semantic security* (p. 15). Attack Game
  2.1 and Definition 2.2 are the book's form of the lecture's game with
  Mallory. The book requires the two messages to have the same length;
  Remark 2.1 explains why.
- **Read** 2.2.5 *Bit guessing: an alternative characterization of
  semantic security* (p. 25). Attack Game 2.4 is the version in the
  lecture, where Mallory guesses which message was encrypted. Theorem 2.10
  says how the two ways to measure her advantage relate.
- **Skim** 2.3.1 *Negligible, super-poly, and poly-bounded functions*
  (p. 28). You need only Definition 2.5, what *negligible* means.
- **Skim** 3.3.2 *The one-time pad is malleable* (p. 53). A cipher that
  hides the message may still let Mallory change it. This is why the
  lecture asks for integrity separately.
- **Skim** 9.2.1 *Chosen ciphertext attacks: a motivating example*
  (p. 360). It is the book's version of the changed address in the
  lecture.
- **Skim** 18.3 *Password protocols: security against direct attacks*
  (p. 719) and 18.5.1 *PRF-based one-time passwords: HOTP and TOTP*
  (p. 735). They are the password and the car key from the lecture.
  **Skim** 18.6.1 *Challenge-response protocols* (p. 740), the first of
  the lecture's three ways to make a recorded login useless: the server
  sends a new random number each time. You meet all of this again in
  weeks 2 and 5.
- **Skim** the start of 21.11.2 *PAKE: an introduction* (p. 906), if you
  want to know more about the protocols made for passwords that the
  lecture mentions, where a recording of a login gives nothing to test a
  guess against.
- **Skim** the case studies 9.8 *Case study: the TLS 1.3 record protocol*
  (p. 383) and 9.10 *Case study: 802.11b WEP, a badly broken system*
  (p. 389), if you want to see the systems that the lecture mentions.
- **Not needed for this lecture:** the rest of 2.2 and 2.3.

In HAC: the reading *HAC Ch 1: Overview of Cryptography* in week 1. The
notes cite it for Kerckhoffs' requirements (p. 14, in 1.4 *Basic
terminology and concepts*), and for the definition of a protocol and
the mechanism failure (Definition 1.55 and Example 1.59, in 1.10
*Protocols and mechanisms*). For the three ways to keep a login fresh,
the notes cite 10.3.1 *Background on time-variant parameters*, which is
in the week-5 reading *HAC Ch 10: Identification and Entity
Authentication*.

### Lecture: Ciphers

Section 1.1, *Historic ciphers*, has no text in version 0.6. For the
ciphers from before the computer, the lecture notes follow HAC. Read:
about 33 pages.

Before the lecture:

- **Skim** Example 2.3 (p. 7), the substitution cipher, and Example 2.6
  (p. 10), which shows why it is not perfectly secure.

After the lecture:

- **Read again** 2.1.2 *Perfect security* (p. 7), now for Theorem 2.4,
  besides Theorem 2.2 from the introduction. Example 2.5 is why the
  ciphertext shows the length.
- **Read again** Attack Game 2.1 and Definition 2.2 (in 2.2.2), and
  Theorem 2.10 (p. 26, in 2.2.5): to be right noticeably more often than
  half of the times is the same as to have an advantage that isn't
  negligible.
- **Read** 2.1.3 *The bad news* (p. 12): Theorem 2.5, Shannon's theorem.
  Perfect secrecy needs at least as many keys as messages.
- **Read** 3.1 *Pseudo-random generators* (p. 45) and 3.2 *Stream
  ciphers: encryption with a PRG* (p. 48). Attack Game 3.1 and Definition
  3.1 define a secure generator. Theorem 3.1 is the lecture's theorem that
  a stream cipher is as good as its generator.
- **Read** 3.3 *Stream cipher limitations: attacks on the one time pad*
  (p. 52): the two-time pad and Venona in 3.3.1, malleability in 3.3.2.
- **Skim** 4.1 *Block ciphers: basic definitions and properties* (p. 96)
  for Attack Game 4.1.
- **Skim** 4.2 *Constructing block ciphers in practice* (p. 107). Look at
  4.2.2 *Exhaustive search on DES: the DES challenges*, at 4.2.3
  *Strengthening ciphers against exhaustive search: the 3E construction*
  (why two keys give little more than one), and at 4.2.4 *Case study: AES*.
- **Skim** 4.3.4 *Quantum exhaustive search attacks* (p. 131), Grover's
  algorithm and what it means for key lengths. It comes back in week 5.
- **Read** 4.4.1 *Definitions* (p. 132) for Attack Game 4.2, the secure
  PRF. **Skim** 4.4.3 *When is a secure block cipher a secure PRF?*
  (p. 134) for Theorem 4.4, the PRF switching lemma.
- **Read** 5.1 to 5.3 (pp. 177–183), up to Attack Game 5.2 and Definition
  5.2, CPA security. Example 5.1 shows that a deterministic cipher is never
  CPA-secure, as in the lecture.
- **Skim** 5.4.2 *Randomized counter mode* (p. 189) and 5.4.3 *CBC mode*
  (p. 194): the constructions, not the proofs. **Skim** 5.4.4 *Case study:
  CBC padding in TLS 1.0* (p. 199).
- **Read** 5.5 *Nonce-based encryption* (p. 201). Look at what each mode
  asks of its nonce. For counter mode (5.5.2, Theorem 5.6), the nonce only
  has to be new each time. For CBC, 5.5.3 *Nonce-based CBC mode* (p. 204)
  shows that the nonce can't simply be the IV.
- **Read** 9.1 *Authenticated encryption: definitions* (p. 358): Attack
  Game 9.1, Definition 9.1 (ciphertext integrity) and Definition 9.2
  (authenticated encryption).
- **Read** 9.2.2 *Chosen ciphertext attacks: definition* (p. 362) and
  9.2.3 *Authenticated encryption implies chosen ciphertext security*
  (p. 363). Theorem 9.1 is the lecture's claim that a cipher with
  authenticated encryption is always IND-CCA2.
- **Read** 9.3 *Encryption as an abstract interface* (p. 365). Look for
  what authenticated encryption does not do: an attacker can still drop,
  reorder or repeat ciphertexts, and the protocol above has to deal with
  that.
- **Skim** 9.4.2 *MAC-then-encrypt is not generally secure: padding oracle
  attacks on SSL* (p. 369) and 9.4.3 *More padding oracle attacks.*
  (p. 372).
- **Read** 9.5 *Nonce-based authenticated encryption with associated data*
  (p. 377) and 9.7 *Case study: Galois counter mode (GCM)* (p. 381).
- **Not needed for this lecture:** 3.4 to 3.9 and 3.11 (3.5, 3.7.1 and
  3.10 come back in week 4), 4.5 to 4.7, and 5.6.

Exercises in the book that the lecture cites: 5.13 *Predictable IVs* (the
attack on CBC with a predictable IV, which BEAST used against TLS 1.0) and
5.14 *An insecure nonce-based CBC mode*.

In HAC: the readings *HAC Ch 6: Stream Ciphers* and *HAC Ch 7: Block
Ciphers* in week 1. Ch 7 has the modes of operation in 7.2.2, and the
classical ciphers in 7.3 *Classical ciphers and historical development*.
The notes cite 7.3.5 *Cryptanalysis of classical ciphers (historical)*
for Kasiski's method and the index of coincidence, and 7.8 *Notes and
further references* (pp. 273–274) for Bellaso. From *HAC Ch 1: Overview
of Cryptography* they cite the classical ciphers (Example 1.31 and Fact
1.40, in 1.5 *Symmetric-key encryption*), the one-time pad on the line
between Moscow and Washington (p. 21, in 1.5.4 *Stream ciphers*), attack
models (1.13.1 *Attacks on encryption schemes*) and the definition of a
protocol (Definition 1.55). They also cite Fact 8.49, that two
definitions of security are equivalent (in 8.7 *Probabilistic public-key
encryption*, in the week-2 reading *HAC Ch 8: Public-Key Encryption*),
and replay and reflection attacks (10.5 *Attacks on identification
protocols*, in the week-5 reading *HAC Ch 10: Identification and Entity
Authentication*).

## Week 2

### Lecture: Cryptographic hash functions

The book splits this lecture's topics over three chapters: hash functions
in Chapter 8, MACs in Chapter 6, and how to put a MAC and a cipher
together in Chapter 9. Read: about 19 pages.

Before the lecture:

- **Skim** the introduction to Chapter 8, *Message integrity from
  collision resistant hashing* (p. 287), and the introduction to
  Chapter 6, *Message integrity* (p. 215).

After the lecture:

- **Read** 8.1 *Definition of collision resistant hashing* (p. 290):
  Attack Game 8.1 and Definition 8.1. Look at the paragraph after the
  definition: for a fixed function, a program that just prints a
  collision always exists. The book's way out is a system parameter that
  is chosen first.
- **Read** 8.3 *Birthday attacks on collision resistant hash functions*
  (p. 293). The probability behind it is in Appendix B.1 *The birthday
  Paradox* (p. 1101).
- **Read** 8.11.1 *Second preimage resistance* (p. 336). The book defines
  one-wayness and second-preimage resistance here, in Definition 8.6,
  late in the chapter. The lecture starts with one-wayness, before
  collision resistance.
- **Read** 8.4 *The Merkle-Damgård paradigm* (p. 295) and Theorem 8.3.
  **Skim** 8.5 *Building Compression Functions* (p. 299), 8.6 *Case
  study: SHA256* (p. 303) and 8.8 *The Sponge Construction and SHA3*
  (p. 313).
- **Read** 6.1 *Definition of a message authentication code* (p. 217):
  Attack Game 6.1 and Definition 6.2, which the book calls existential
  unforgeability under a chosen message attack. The book's game is a
  little stronger than the lecture's. In the book a new tag on a message
  that was already tagged also counts as a forgery (p. 219); in the
  lecture the forgery must be on a new message. For a MAC with one valid
  tag per message, as in the lecture, the two are the same.
- **Skim** 6.2 *MAC verification queries do not help the attacker*
  (p. 220) for Theorem 6.1, and 6.3 *Constructing MACs from PRFs* (p. 223)
  for Theorem 6.2.
- **Skim** 6.5 *From prefix-free secure PRF to fully secure PRF (method
  1): encrypted PRF* (p. 231). Look at the attack after Theorem 6.5: two
  messages that collide inside the MAC still collide when both are
  extended in the same way. The lecture uses it against HMAC.
- **Read** 8.7 *Case study: HMAC* (p. 307). Look at the extension attack
  on the naive way to make a tag from a hash function, and at 8.7.2 *The
  HMAC standard*.
- **Skim** 8.2 *Building a MAC for large messages* (p. 291) for Theorem
  8.1, hash-then-MAC.
- **Read** 9.4.1 *Encrypt-then-MAC* (p. 367) and Theorem 9.2. This is the
  book's version of the lecture's theorem that encrypt-then-MAC is as
  good as its two parts. Because of the stronger MAC game above, the
  book's theorem holds for any secure MAC; the lecture asks for a MAC that
  gives each message one valid tag. **Skim** Theorem 9.4 (p. 379), the
  nonce-based version.
- **Skim** 8.10.2 *Random oracles: a useful heuristic* (p. 327). The
  lecture says what a proof in this model does and does not promise.
- **Not needed for this lecture:** 8.1.1, Chapter 7, 6.4, and 6.6 to 6.11,
  unless you want to know how CBC-MAC, CMAC and PMAC work.

Exercises in the book that the lecture cites: 9.8 *Choose independent
keys* (a good cipher and a good MAC that fail together under one key), and
8.15 *Fixed points* and 8.16 *Finding second preimages in Merkle-Damgård*.

In HAC: the reading *HAC Ch 9: Hash Functions and Data Integrity* in
week 2. It has the hash functions in 9.2 to 9.4, with Merkle's method in
Algorithm 9.25, and the MACs in 9.5 *Keyed hash functions (MACs)*.

### Lecture: Asymmetric crypto

Read: about 23 pages.

Before the lecture:

- **Skim** 10.1 *A toy problem: anonymous key exchange* (p. 399) and the
  introduction to Chapter 11, *Public key encryption* (p. 434).
- **Skim** the introduction to Chapter 2, *Encryption* (p. 4). It says
  that storing a file for oneself is also encryption; the lecture comes
  back to that.
- **Skim** Appendix A *Basic number theory* (p. 1096) if computing modulo
  a prime is new to you.

After the lecture:

- **Read** 10.4 *Diffie-Hellman key exchange* (p. 406), and 10.5
  *Discrete logarithm and related assumptions* up to Definition 10.8
  (pp. 408–411). Attack Games 10.4 to 10.6 are the three problems of the
  lecture: discrete logarithm, computational and decisional
  Diffie-Hellman.
- **Skim** 16.1.3 *Information leakage in composite order groups*
  (p. 686): why the lecture uses a g of prime order.
- **Read** 10.7 *Attacks on the anonymous Diffie-Hellman protocol*
  (p. 417), the man in the middle.
- **Read** 10.3 *A trapdoor permutation scheme based on RSA* up to
  10.3.1 (pp. 403–405), with Theorem 10.1.
- **Read** 11.2 *Basic definitions* for Attack Game 11.1, and 11.3.1
  *The need for randomized encryption* (pp. 436–439), and the scheme at
  the start of 11.5 *ElGamal encryption* (pp. 445–446). **Skim** 11.3.2
  *Semantic security against chosen plaintext attack* (p. 439) for
  Theorem 11.1: with many ciphertexts the
  advantage grows at most with their number. The lecture's ElGamal, where
  the message is a group element, is the book's Exercise 11.5
  *Multiplicative ElGamal*; the attack in Exercise 11.6 is the one in the
  lecture.
- **Read** 12.1 *Basic definitions* (p. 467), the CCA game, and **skim**
  12.4 *CCA-secure ElGamal encryption* (p. 479). Theorem 12.4 and Remark
  12.1 are the check and the assumptions that the lecture names. The book
  calls the assumption interactive CDH (ICDH).
- **Skim** 12.8.3 *Bleichenbacher’s attack on the RSA-PKCS1 encryption
  scheme* (p. 505).
- **Read** 13.1 *Definition of a digital signature* (p. 528), Attack Game
  13.1.
- **Read** 13.8 *Certificates and the public-key infrastructure* with
  13.8.1 *Coping with malicious or negligent certificate authorities*
  (DigiNotar, certificate transparency), up to 13.8.2 (pp. 566–571).
  **Skim** 13.8.2 *Certificate revocation* (p. 571).
- **Skim** 13.7 *Signcryption: combining signatures and encryption*
  (p. 549). Theorem 13.8 is the one the lecture names; weeks 4 and 6 use
  Theorem 13.9.
- **Skim** 21.3 *Perfect forward secrecy and a protocol based on ephemeral
  encryption* (p. 867) for the definition of forward secrecy. Weeks 5 and
  6 come back to it.
- **Not needed for this lecture:** 10.2, 10.6, 11.4, 12.3 (its Theorem
  12.2 comes back in week 5), 12.5, and the proofs in 13.4 and 13.5.

In HAC: the readings *HAC Ch 8: Public-Key Encryption* (RSA in 8.2,
ElGamal in 8.4) and *HAC Ch 11: Digital Signatures* in week 2. The notes
cite Ch 11 for ElGamal signatures (11.5.2 *The ElGamal signature
scheme*, with Algorithm 11.64 and Notes 11.66 and 11.67), which the book
has only as DSA and ECDSA, in the case study in 19.3. For the history of
public-key cryptography they cite HAC p. 47, in 1.14 *Notes and further
references* (in *HAC Ch 1*), and 11.9 *Notes and further references*.
Diffie-Hellman key agreement is in 12.6.1 *Diffie-Hellman and related
key agreement protocols*, in the week-5 reading *HAC Ch 12: Key
Establishment Protocols*.

### Lecture: Applied hash functions

The lecture notes name the three sections to read: 8.12 for commitments,
8.9 for hash trees and 18.4 for stored passwords. Read: about 21
pages.

Before the lecture:

- **Skim** 3.12 *A fun application: coin flipping and bit commitment*
  (p. 88). In the book Bob commits and Alice receives, the other way round
  from the lecture.

After the lecture:

- **Read** 8.12 *A fun application: commitments and auctions* (p. 343).
  Look for binding and hiding, and Definition 8.8. Remark 8.1 shows that
  encryption need not be binding, so it doesn't make a commitment.
- **Read** 8.9 *Merkle trees: proving properties of a hashed list*
  (p. 320) and 8.9.1 *Authenticated data structures* (p. 323), with
  Theorem 8.8.
- **Read** 18.3.1 *Password cracking using a dictionary attack* (p. 720)
  and 18.4 *Making dictionary attacks harder* (p. 724): public salts,
  slow hash functions and memory-hard hash functions. Week 5 comes back
  to them.
- **Skim** 18.7 *A fun application: rainbow tables* (p. 742).
- **Skim** 8.10.1 *The key derivation problem* (p. 325) and 8.10.5 *Case
  study: HKDF* (p. 335).
- **Not needed for this lecture:** 8.10.3, 8.10.4 and 8.11.2 to 8.11.4.

The book has no section on how block chains work; it mentions them only
in passing.

In HAC: the reading *HAC Ch 9: Hash Functions and Data Integrity* in
week 2. Hash trees are in 13.4.1 *Authentication trees* and stored
passwords in 10.2.1 *Fixed password schemes: techniques*, which has the
salt; they are in the week-5 readings *HAC Ch 13: Key Management
Techniques* and *HAC Ch 10: Identification and Entity Authentication*.
The notes cite HAC for the definition of a protocol (Definition 1.55).

## Week 3

The HAC reading of week 3, *HAC Ch 14: Efficient Implementation*, is
about the arithmetic behind the public-key methods. This page has no
reading beside it.

### Lecture: ZKP protocols

The lecture notes say that Chapters 19 and 20 cover the lecture, with more
general theorems and full proofs. Read: about 19 pages.

Notation: the book writes Schnorr's protocol with secret α, public key
u = g^α, and the conversation (u_t, c, α_z). The notes write x, y = g^x and
the transcript (t, c, s). It is the same protocol.

Before the lecture:

- **Skim** the opening of 19.1 *Schnorr’s identification protocol*
  (p. 755) up to Figure 19.1.

After the lecture:

- **Read** 19.1 *Schnorr’s identification protocol* (p. 755) and 19.1.1
  *Honest verifier zero knowledge and security against eavesdropping*
  (p. 760). Look for Theorems 19.1, 19.3 and 19.4. Lemma 19.2 is the
  bound that the lecture uses for extracting the secret from two accepted
  transcripts.
- **Skim** the attack games against identification: Attack Game 18.1
  (p. 720) in 18.3 *Password protocols: security against direct attacks*,
  and Attack Game 18.2 (p. 733) in 18.5 *One time passwords: security
  against eavesdropping*.
- **Read** 19.4 *Sigma protocols: basic definitions* (p. 771), with
  19.4.1 *Special soundness* and 19.4.2 *Special honest verifier zero
  knowledge*.
- **Read** 19.5.2 *The Chaum-Pedersen protocol for DH-triples* (p. 777)
  and 19.7 *Combining Sigma protocols: AND and OR proofs* (p. 787).
- **Read** the start of 19.2 *From identification protocols to
  signatures* (pp. 762–763), Schnorr's signature scheme. **Skim** 19.2.2
  *Security analysis of Schnorr signatures* (p. 764).
- **Skim** 19.3 *Case study: ECDSA signatures* (p. 770).
- **Read** 20.1 *Languages and soundness* (p. 823), and 20.3
  *Non-interactive proof systems* up to 20.3.3 (pp. 831–834): the voting
  example in 20.3.1 and the Fiat-Shamir transform in 20.3.3. **Skim**
  20.3.4 to 20.3.6.
- **Skim** 20.2 *Proving properties on encrypted data* (p. 824).
- **Not needed for this lecture:** 19.8 to 19.10 and 20.4 to 20.7.
  Sections 20.5 to 20.7 have no text in version 0.6.

In HAC: 10.4 *Customized and zero-knowledge identification protocols*,
with Schnorr's protocol in 10.4.4, in the week-5 reading *HAC Ch 10:
Identification and Entity Authentication*.

### Lecture: Non-cryptographic attacks (side channels)

This lecture has its own material. The book has a few sections that fit:

- **Skim** 4.3.2 *Side-channel attacks* (p. 126): timing attacks that use
  the cache, and power attacks, both on AES.
- **Skim** 4.3.3 *Fault injection attacks on AES* (p. 130) and 16.4.3 *A
  fault injection attack on optimized RSA* (p. 701).

The book has nothing on Spectre, Rowhammer or time-of-check-to-time-of-use.
Section 7.7, *A fun application: timing attacks*, has no text in version
0.6. There is no HAC reading for this lecture.

### Lecture: MPC protocols

This lecture has its own material. If you want the book's version:

- **Skim** 23.1 *The basic idea of MPC* (p. 998).
- **Skim** 23.3 *Garbled circuits: another approach to MPC* (p. 1018), up
  to 23.3.4, and the 2-party protocol in 23.3.6 (p. 1029). It uses
  oblivious transfer: the evaluator gets the labels for its own input
  bits, and the other party doesn't learn them.
- **Skim** 11.6 *A fun application: oblivious transfer based on
  Diffie-Hellman* (p. 451), the oblivious transfer that 23.3.6 uses.
- **Not needed for this lecture:** the rest of Chapter 23. It is far more
  formal than this course.

There is no HAC reading for this lecture.

## Week 4

### Lecture: Randomness

This lecture has its own material. The book fits in places:

- **Skim** 3.10 *Generating random bits in practice* (p. 80): how an
  operating system collects entropy, and the hardware generator in Intel
  processors.
- **Skim** 3.5 *The next bit test* (p. 64) and 3.7.1 *An example
  cryptanalysis: the linear congruential generator* (p. 70).
- **Skim** 16.4.2 *Attacks on RSA resulting from poor key generation*
  (p. 698): what happens to RSA keys when a device has too little
  entropy.

The book has no chapter on statistical tests of random generators, and no
algorithms for testing primality.

In HAC: the readings *HAC Ch 5: Pseudorandom Bits and Sequences* in
week 4, with the statistical tests in 5.4 *Statistical tests*, and *HAC
Ch 4: Public-Key Parameters*, with the primality tests in 4.2
*Probabilistic primality tests*.

### Real-world crypto, part I: the digital postbox

Before the tutorial, look again at what you read for weeks 1 and 2: 9.1,
11.2, 12.1 and 13.1. Read: about 4 pages.

After the tutorial:

- **Skim** the start of 13.7 *Signcryption: combining signatures and
  encryption* (p. 549).
- **Read** 13.7.3 *Constructions: encrypt-then-sign and
  sign-then-encrypt* (p. 556). One of the two steps in
  the proof of the tutorial's theorem about the letter is half of the
  proof of Theorem 13.9. Look at what goes wrong when the names of sender
  and receiver are left out.
- **Skim** Theorem 12.1 (p. 468): with many letters the advantage grows at
  most with their number.
- **Skim** Exercises 11.9 and 12.5, *Modular hybrid construction*: why a
  good public-key method for the key and a good authenticated cipher for
  the letter give a good whole.
- **Skim** 22.1 *Shamir’s secret sharing scheme* (p. 926), for the key
  that is split between friends.

In HAC: no reading in week 4 is about the tutorial. The nearest are 12.5.2
*Protocols combining PK encryption and signatures* and 12.7 *Secret
sharing*, in the week-5 reading *HAC Ch 12: Key Establishment Protocols*.

## Week 5

### Lecture: Protocol design (four parts)

The slides name HAC as the literature, and this week's HAC readings stay:
*HAC Ch 10: Identification and Entity Authentication*, *HAC Ch 12: Key
Establishment Protocols*, *HAC Ch 13: Key Management Techniques* and *HAC
Ch 15: Patents and standards*. Read the following in parallel with them.
Chapter 18 of the book treats what HAC Ch 10 does, and Chapter 21 what
HAC Ch 12 does. Read: about 30 pages, and 13 pages that you read in
week 2.

In parallel with *HAC Ch 10*:

- **Read** the introduction to Chapter 18, *Protocols for identification
  and login* (pp. 715–717). It orders the attacks on a login from the
  weakest to the strongest: direct attacks, eavesdropping and active
  attacks, with a door lock, a car key, a fake cash machine and phishing
  as examples. It also says why a login alone doesn't protect what comes
  after it: a man in the middle can pass the login on and then take over
  the session.
- **Read** 18.1 *Interactive protocols: general notions* (p. 717) and 18.2
  *ID protocols: definitions* (p. 718), with Definition 18.1. A protocol
  is run many times, each run is a protocol instance, and a party may run
  several instances at once. You can skip 18.1.1 *Mathematical details*.
- **Read** 18.3 *Password protocols: security against direct attacks*
  (p. 719), with Attack Game 18.1 (p. 720). **Read again** 18.3.1
  *Password cracking using a dictionary attack* and 18.4 *Making
  dictionary attacks harder* (pp. 720–733) from week 2. HAC has passwords
  in 10.2 *Passwords (weak authentication)*.
- **Read** 18.5 *One time passwords: security against eavesdropping*
  (p. 733), with Attack Game 18.2, 18.5.1 *PRF-based one-time passwords:
  HOTP and TOTP* (p. 735) and 18.5.2 *The S/key system* (p. 737). HAC
  has them in 10.2.5 *One-time passwords (towards strong
  authentication)*.
- **Read** 18.6 *Challenge-response: security against active attacks*
  (p. 738). In Attack Game 18.3 (p. 739) the adversary may talk to many
  instances of the prover at the same time, with the messages
  interleaved. The book points out that no protocol of a single message
  is secure against such attacks (p. 739). 18.6.1 *Challenge-response
  protocols* (p. 740) gives a protocol with a MAC, where the verifier
  must keep its key secret (Theorem 18.6, p. 741), and one with a
  signature, where it need not (Theorem 18.7, p. 742). HAC has
  challenge-response in 10.3 *Challenge-response identification (strong
  authentication)* and the attacks in 10.5 *Attacks on identification
  protocols*.

In parallel with *HAC Ch 12*:

- **Read** 21.1 *Identification and AKE* (p. 857). A login followed by a
  key exchange, or a key exchange followed by a login, still lets a man
  in the middle in. The two must be woven together.
- **Read** 21.2 *An encryption-based protocol* (p. 858). Protocol AKE1
  uses a certificate authority, encryption and a signature. 21.2.1
  *Insecure variations* (p. 861) leaves out one part at a time and
  attacks each variation; 21.2.2 *Summary* (p. 866) names the three kinds
  of attack: key recovery, replay and identity misbinding. HAC has the
  classic flaws in 12.9.1 *Attack strategies and classic protocol flaws*.
- **Read** 21.3 *Perfect forward secrecy and a protocol based on ephemeral
  encryption* (p. 867), which you skimmed in week 2. HAC defines perfect
  forward secrecy in Definition 12.16, in 12.2.3 *Assumptions and
  adversaries in key establishment*.
- **Skim** 21.4 *HSM security* (p. 869): what is still secure if the
  secrets that one run of the protocol generates leak, for example to
  malware. Each side must get the other to sign a random challenge, so
  such a protocol has three messages.
- **Read** 21.10 *Case study: TLS session setup* (p. 897), for part 3: the
  key exchange of TLS 1.3. 21.10.1 *Authenticated key exchange with
  preshared keys* (p. 900) has session resumption and 0-RTT data, which
  can be replayed.

In parallel with *HAC Ch 13* and *HAC Ch 15*, this page gives only two
sections: 13.8 *Certificates and the public-key infrastructure*, which
you read in week 2 (HAC has certificates in 13.4.2 *Public-key
certificates*), and, for part 4:

- **Skim** 13.9 *Case study: legal aspects of digital signatures*
  (p. 573). It covers the United States and the EU directive of 1999.

The book has nothing on 4G and 5G mobile networks.

### Lecture: Quantum computers and post-quantum cryptography

The lecture notes recommend the lecture notes by de Wolf for the proofs,
and Section 16.5 of this book as a short overview. Read: about 4
pages.

After the lecture:

- **Read** 16.5 *Quantum attacks on factoring and discrete log* (p. 705).
  It is two pages on Shor's algorithm, as period finding.
- **Read again** 4.3.4 *Quantum exhaustive search attacks* (p. 131),
  Grover's algorithm and what it means for key lengths.
- **Skim** 15.3.1 *The curves secp256r1 and secp256k1* (p. 620): how many
  steps the best known attacks on today's curves need.
- **Read** 14.1 *Basic Lamport signatures* (p. 584). **Skim** 14.3
  *Winternitz one-time signatures* (p. 589) and 14.6 *From one-time
  signatures to many-time signatures* (p. 596).
- **Skim** 12.6 *CCA security via a generic transformation* (p. 494), the
  Fujisaki-Okamoto transformation, with Theorem 12.10, and Theorem 12.2
  (p. 475) in 12.3.
- Chapter 17, *Post-quantum cryptography from lattices*, has no text in
  version 0.6. The book does not describe the lattice-based methods in the
  lecture.

There is no HAC reading for this lecture.

## Week 6

### Real-world crypto, part II: protocol design for the postbox

The lecture notes point to Chapter 21, which treats protocols that agree on
a key and attacks several of them in the same way as the tutorial does.
You read much of it in week 5. Read: about 8 new pages.

Before the tutorial:

- **Read again** 18.6 *Challenge-response: security against active
  attacks* (p. 738), with Attack Game 18.3 (p. 739), and 18.6.1
  *Challenge-response protocols* (p. 740), with Theorem 18.7 (p. 742).
  The tutorial has an exercise on that theorem, *Who is wrong?*

After the tutorial:

- **Read again** 21.3 *Perfect forward secrecy and a protocol based on
  ephemeral encryption* (p. 867), and 21.2.1 *Insecure variations*
  (p. 861), from week 5.
- **Read** 21.8 *Channel bindings* (p. 884) and 21.11.1 *Phishing attacks*
  (p. 903).
- **Read again** 13.7.3 *Constructions: encrypt-then-sign and
  sign-then-encrypt* (p. 556), for Theorem 13.9. **Read** 13.7.5
  *Additional desirable properties: forward secrecy and non-repudiation*
  (p. 562). Exercise 13.16 *Insecure signcryption* has the attack from the
  tutorial: the sender signs her own name together with the ciphertext,
  and Mallory does the same with hers.
- **Skim** 12.7 *CCA-secure public-key encryption with associated data*
  (p. 501), which the tutorial's theorem needs.
- **Skim** the introduction to Chapter 2, *Encryption* (p. 4), again: to
  store a file and read it later is to send oneself a message.
- **Skim** 21.5 *Identity protection* (p. 876) and 21.12 *Key exchange
  using an online trusted third party* (p. 914). You read 21.4 *HSM
  security* in week 5.
- **Not needed for this lecture:** 21.9 *Formal definitions* (p. 885).

In HAC: there is no HAC reading in week 6; the tutorial builds on the
week-5 readings. The notes cite replay and reflection attacks (10.5
*Attacks on identification protocols*, in *HAC Ch 10*) and the definition
of a protocol (Definition 1.55, in *HAC Ch 1*). In *HAC Ch 12*, 12.9.1
*Attack strategies and classic protocol flaws* has the reflection and
interleaving attacks.

### Lecture: Formal methods for cryptography

The book doesn't treat tools for formal analysis of protocols. It has no
text on Signal or on Tor either; Section 21.13, *A fun application:
establishing Tor channels*, has no text in version 0.6. Section 2.4, *A fun
application: anonymous routing* (p. 35), shows the idea of onion routing.

In HAC: 12.9.2 *Analysis objectives and methods*, in the week-5 reading
*HAC Ch 12: Key Establishment Protocols*, lists formal methods among the
ways to analyse a protocol, with the BAN logic as an example.

## How to use the book with the lecture notes

- **Read the notes first.** Where the notes follow the book, they cite
  the section, theorem or exercise. Go to the book when you want another
  explanation, the full definition or the proof.
- **Read the statement, then the proof idea.** The preface says that every
  security theorem is followed by a proof idea, and that you can skip the
  detailed proofs on a first reading. Do that. You can also skip the
  sections called *Mathematical details*.
- **Translate the notation.** The book's adversary plays against a
  *challenger*, and an advantage is written with the name of the game, for
  example SSadv[A, E] for semantic security. The notes give the adversary
  a name, Eve or Mallory, and keep the notation as small as they can.
  Where a definition in the notes differs from the book's, as for MACs in
  week 2, the notes say so.
- **Look at the exercises.** The preface recommends reading through them
  even if you don't solve them.
- **Some parts are not written yet.** Chapters 1 and 17 and a few
  sections have no text. The *Notes* section at the end of each chapter,
  where the references to the literature are to go, says that they are
  still to be added. The lecture notes give the references.
