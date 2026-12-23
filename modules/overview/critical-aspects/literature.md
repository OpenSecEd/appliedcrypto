# Critical aspects: what the research says

This file collects what studies report about difficulties in learning
cryptography, topic by topic, as a base for the quizzes and the lectures.
A critical aspect is relative to the learners. Nothing here shows that an
aspect is critical for the students of this course: the quiz data has to
show that.

How to read the tables:

- **Kind**: (a) a study identified the aspect as critical; (b) a study
  documents the difficulty and *we* infer the aspect; (c) we found no
  study, and the aspect follows only from the structure of the subject.
- **Evidence** gives the key in `evidence-D.bib`, the population and the
  size. "Abstract" means that only the abstract was read.
- Rows are ranked by the strength of the evidence within each topic.
- **Outcome** is the intended learning outcome of the course that lies
  closest, in our judgement. The outcomes are in
  `modules/overview/content.md`: CO1 use the terminology correctly, CO2
  describe concepts and explain their security properties, CO3 find and use
  documentation of libraries and standards, CO4 identify and categorise
  threats, suggest countermeasures and present the reasoning. "None" means
  that no outcome covers the aspect by itself.
- **None found** means that our searches gave no study with data on
  learners. IEEE Xplore was not searched (its quota for the day was
  spent), and DBLP only by title, so there may be some.
- The two last columns are our suggestions, not findings.

## In general

- **No row is of kind (a).** We found no study that applies variation
  theory or phenomenography to cryptography. The closest is a study of
  cryptography courses that names eight troublesome areas and two
  threshold concepts, but its abstract does not say which
  (Kuzminykh2021Threshold, abstract). It has to be read before we claim
  to be first.
- **Few studies look at concepts.** A systematic review of two databases
  found 11 of 234 papers with concrete difficulties at the level of
  concepts (Huang2026Dissertation).
- **Most of the numbers come from users, not students.** The interviews
  with students (Thompson2018Misconceptions, 25 analysed) list kinds of
  misconceptions and say nothing about how common they are. The counts in
  the tables are mostly from the public and from developers.
- **Small studies may overstate.** A survey in 12 countries (n = 12,351)
  saw uncertainty more than firm misconceptions (Herbert2023World). A
  quiz answer can therefore be a guess and not a belief.
- **The best supported difficulty is choosing the right primitive and the
  right key.** Signatures against encryption, and whose key, recur in three
  parts of one dissertation (Huang2026Dissertation): answers from 12
  instructors, a pilot with 14 students and a class of 89. The class was
  mostly from business, social science and the arts, and had not been
  taught cryptography. Its numbers are shares of the choices in a game that
  taught the subject, so they show what is hard at first, not what remains:
  93.2 % passed the level with signatures within two attempts. Closer to
  our students, 10 of 22 computer science students held some misconception
  about signatures or keys after months of signing
  (Shittu2026CommitSigning).
- **For most of the later topics we found no data on learners.** This holds
  for zero-knowledge proofs, commitments, hash properties and replay, among
  others; see "Gaps".
- **The aspects do not cover the outcomes evenly.** Of the 44 rows, 24
  belong to CO2, 12 to CO4, 4 to CO1 and only 2 to CO3. We did not search
  for whether students can find and use documentation. Two rows in topic 8
  fit no outcome: they are about what a quantum computer is, and the course
  needs them only to explain the threat (CO4).
- **Integrity may stay difficult after teaching.** After a tutorial, 25
  non-experts understood encryption better, but some confusion about
  integrity and authenticity remained (Bai2020E2EE, abstract; a small lab
  study).

## Topic 1: Introduction

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| Encryption is thought to also stop changes, theft and loss: "encrypted" means "secure". | The security goals are separate, and one mechanism gives some of them. | CO2 | Thompson2018Misconceptions (students after a security course, 25); Scheponik2016Reason (same interviews); AbuSalma2017Obstacles (users, 60: nobody named integrity unprompted; 50 did not think that messages can be changed in transit, though 40 thought that the provider can tamper with them; this is about messages in general, not about what encryption does); Huang2026Dissertation (confusing the goals is one example in a theme named by 6 of 12 instructors) | (b) | Varies: what the adversary does (reads, changes, sends in another's name, blocks). Invariant: the same encrypted message and key. Then the goal is invariant and the mechanism varies. | The same encrypted message, met by an adversary who reads, one who changes and one who blocks. |
| Anything secret at login is "encryption"; a second factor is another layer of it. | What a key is used for: to transform a message, or to show who one is. | CO1 | Krombholz2019HTTPS (18 users and 12 administrators); AbuSalma2017Obstacles (10 of 60) | (b) | Varies: what is done with the secret (shown to a server, used to transform the message). Invariant: the secret, the two parties and the message. | A password checked by a server against a password from which a key is derived. |
| Security is thought to need a secret method. A person who knows how the protocol works could break it. | What has to be secret: the key, not the algorithm (Kerckhoffs). | CO2 | AbuSalma2017Obstacles (users, 51 of 60); AbuSalma2018Mental (public, 125: a third thought that a technically trained person could break the tool, and 60 % gave knowledge of the protocol as the reason; whether that is 60 % of all or of the third is unclear). No study of students found. | (b) | Varies: what the adversary knows (nothing, the algorithm, the key). Invariant: the cipher and the message. | The algorithm is published, against the key is leaked. |
| The adversary is left out or made too weak; sender and recipient are taken as honest. Among users the reverse: some adversaries can do anything. | A claim of security is relative to an adversary with stated abilities and goals. | CO4 | Thompson2018Misconceptions (25); Huang2026Dissertation (pilot, 14: none named all three persons as possible adversaries, which the author thinks the game may have caused); AbuSalma2017Obstacles (58 of 60: agencies can monitor anyone). **Against**: YoungKrishnamurthi2021Adversarial and Jensen2025Mindset (new computing students reason fairly well about adversaries; both abstract) | (b), contested | Varies: the adversary's abilities (listens, changes, is the provider, is the recipient). Invariant: the system and the goal. | One system judged against two adversaries, secure against the one and not against the other. |
| Encryption is thought to hide who talks with whom, when and where. | What encryption leaves outside: metadata, the endpoints, the network. | CO4 | Schaewitz2022School (pupils aged 12 to 16: 60 of 86 before teaching, many still after); Lindmeier2020Secrets (pupils lack a picture of the network, abstract) | (b) | Varies: which piece of information is asked for (content, parties, time, size). Invariant: one encrypted message on its way. | The content against the parties of the same message. |
| Encryption is infallible, or it is broken already; nothing on the Internet can be secure. | Security comes in degrees that depend on assumptions. | CO4 | Huang2026Dissertation (one example in a theme named by 3 of 12 instructors); Thompson2018Misconceptions (some students) | (b), weak | See "breakability" in topic 2. | See topic 2. |

## Topic 2: Ciphers

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| Encrypted data cannot be changed; or a change makes the text "nonsense", so it is noticed. | Malleability: confidentiality does not give integrity, and a change can be chosen and go unnoticed. | CO2 | The first half as in topic 1. The second half: AbuSalma2017Obstacles (5 of 60 users thought that a change is noticed, one of them because the text becomes nonsense). No study found of what students think about malleability. BonehShoup2023 for the subject. | (b) for integrity, (c) for malleability | Varies: the scheme (stream cipher or CTR, CBC, authenticated encryption). Invariant: the message and the flipped bit of the ciphertext. | What the recipient sees after the same flipped bit in two schemes. |
| The procedure itself is taken for the shared secret; the key is not seen as an input. | Key and algorithm are separate; the key is an input that can be changed. | CO1 | WuZappala2018Tree (US adults, 19: "many", no count) | (b) | Varies: the key. Invariant: algorithm and message. Then the reverse. | Two persons with the same program and different keys. |
| Estimates of the time to break encryption go from minutes to practically never; "everything can be broken". | Breakability: the cost of trying all keys grows with the key length, and differs from a flaw in the cipher and from security without limits on computing. | CO2 | WuZappala2018Tree (19); Huang2026Dissertation (weak grasp of exhaustive search is one example in a theme named by 3 of 12 instructors). No study found that asked students about key length. | (b) | Varies: the key length, by one bit and by a factor of two. Invariant: the cipher and the adversary. Then the adversary's computing power varies. | One bit more against twice as many bits. |
| The same key and settings give the same ciphertext, and this is not seen as a problem (ECB, constant IV). A program that works is taken to be secure. | Whether equal messages give equal ciphertexts: encryption needs randomness or state. | CO2 | Egele2013Misuse (11,748 apps: 7,656 with ECB, mostly the library's default; 1,932 with a constant IV); Hazhirpasand2021Hurdles (383 posts; AES modes and key sizes a common question); Acar2017Usability (256 developers: 78 of 396 working solutions insecure but believed secure) | (b), weak: errors in code, which the library partly explains | Varies: the mode (ECB, CTR, CBC). Invariant: the message with two equal blocks and the key. Then the message is sent twice. | Two equal blocks, and the same message on two days. |
| A quantum computer is thought to follow every path, so to try every key, at the same time. | What a quantum search does: about the square root of the number of keys in evaluations of the cipher, and one answer when it is measured (Grover1996 and Aaronson2021 in `ltnotes.bib` of the quantum lecture). | CO2 | Meyer2023Hype (one of six instructors says that students bring "every path simultaneously" from the media; the step from paths to keys is ours). No study found that asked learners about key search. See topic 8. | (b), weak: an instructor's word | Varies: the number of keys. Invariant: the quantum computer. | How the number of evaluations grows when there are four times as many keys. |
| None found: reuse of a nonce or of a stream cipher key. | What must be unique, what must be unpredictable and what must be secret. | CO3 | None found. BonehShoup2023 for the subject. | (c) | Varies: whether the nonce repeats. Invariant: key and mode. Then the nonce is unique but public. | A nonce that is public against one that is repeated. |
| None found: perfect secrecy. | The adversary has no limit on computing, and the key is as long as the message and used once. | CO2 | None found. Lodi2022Grade10 taught the one-time pad to 14 pupils, but reports no result per concept. BonehShoup2023 for the subject. | (c) | Varies: one condition at a time (the key's length, its randomness, its reuse). Invariant: the operation XOR. | The one-time pad used once and used twice. |
| None found: definitions of security (chosen plaintext, chosen ciphertext). | The definition says what the adversary may do and what counts as success. | CO2 | No study found. One teacher names semantic security as still hard to convey (Borodzhieva2025BlumGoldwasser, abstract; no measurement). BonehShoup2023 for the subject. | (c) | Varies: what the adversary may ask for. Invariant: the cipher, for example ECB. | One cipher that is secure under one definition and not under another. |
| None found: that Grover's algorithm makes a 128-bit key worth 64 bits, or that more quantum computers help as much as more classical ones. | The number of evaluations is not the cost: they have to be made one after another, so S quantum computers together are only √S times faster (Zalka1999 and JaquesEtAl2020 in the same `ltnotes.bib`). | CO2 | None found. | (c) | Varies: the number of computers (one, a thousand). Invariant: the key length. Then the kind of computer varies. | A thousand classical computers against a thousand quantum computers. |
| None found: that a very large number of keys makes a classical cipher secure. | The number of keys limits only the search through all keys. The structure of the text can survive the encryption and give another way in. | CO2 | None found. What is reported is that the procedures are hard to learn: Lestari2019Caesar (students, 20: 80 % found the material on Caesar, Vigenère and RSA hard). BonehShoup2023 for the subject. | (c) | Varies: the cipher (Caesar, substitution, Vigenère with longer keys, one-time pad). Invariant: the text. | Trying all tables of a substitution cipher against counting its letters. |

**The search behind "none found".** All searches were made on 23 December
2026, in English and in titles and abstracts, on OpenAlex, Scopus, Web of
Science, arXiv and Semantic Scholar.

- The session `tilkry-ca-gaps12` ran one query each on perfect secrecy, on
  modes, nonces and malleability, on Kerckhoffs and obscurity, on
  definitions of security, and on key length and exhaustive search, each
  together with words for learners. It gave 408 records with 379 different
  titles. Of these, 68 have no abstract, 53 have an abstract without any
  word for learners, teaching or difficulty, and 26 are about other fields.
  In the abstracts of the other 232 every sentence with such a word was
  read. Two say something about people: Borodzhieva2025BlumGoldwasser and
  Tupsamudre2020SAST. The rest describe tools, courses, books and systems.
- The session `tilkry-ca-gaps2` asked about quantum search and key length,
  and about classical ciphers:

| Concepts | OpenAlex | Scopus | Web of Science | arXiv | Semantic Scholar |
|---|---|---|---|---|---|
| Quantum computers or quantum search, with misconceptions | 265 of 266 | 52 | 41 | 43 | 204 of 207 |
| Quantum search or attacks, cryptography, with learners | 526 | 213 of 220 | 55 | 21 | 264 |
| Grover's algorithm, with learners | 84 | 35 | 16 | 9 | 52 of 53 |
| Classical ciphers, frequency analysis or cryptanalysis, with learners | 5,621 of 5,623 | 2,218 of 2,231 | 952 of 954 | 10 | 3,606 of 3,631 |
| Ciphers or frequency analysis, with misconceptions | 427 | 554 | 91 | 4 | 279 of 280 |
| Classical ciphers alone, with learners | 228 | 70 of 71 | 20 | 2 | 165 |

  They gave 10,450 records with 9,776 different titles, 1,305 of them
  without an abstract. The 351 best placed were screened, 8 of them kept,
  and none of 30 drawn from the rest was relevant. All titles and abstracts
  were also searched by program for the concepts together with words for
  learners, and the 593 titles that came out were read. The records on
  Grover's algorithm and on classical ciphers describe lessons, tools and
  games. Papers on Grover's algorithm for students that we could not open
  may hold more: they are listed in the search appendix.
- The course's own review of quantum computing found no study that tests the
  idea "tries all answers at once" either.

## Topic 3: Hash functions and MACs

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| Hashing is taken for a form of encryption, so a digest can be "decrypted". | Whether there is a way back: encryption has a key that gives the message back, a hash function has neither. | CO1 | Thompson2018Misconceptions (students, 25: hashing and encryption conflated); Huang2026Dissertation (one example in a theme named by 6 of 12 instructors); Naiakshina2017Password (2 of 20 students lacked basic knowledge of hashing, which does not show that they took it for encryption) | (b) | Varies: the operation (encryption, hash function). Invariant: the message and who sees the result. | Who can get the message back, from a ciphertext and from a digest. |
| None found: a hash function has no key, so an adversary who changes the message can compute a new digest. | Keyed or not: who can compute the tag. | CO2 | None found. BonehShoup2023 for the subject. | (c) | Varies: whether the tag needs a key. Invariant: the message, the channel and the change that the adversary makes. | A message sent with its digest against the same message sent with a MAC. |
| None found: one-wayness, second preimages and collisions. | What the adversary is given and what they may choose themselves. | CO2 | None found. | (c) | Varies: what is given (a digest, a message, nothing). Invariant: the hash function. | An adversary who has to match a given contract against one who writes both contracts. |

## Topic 4: Asymmetric cryptography

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| A signature is thought to hide the message, or signing is thought to be a kind of encryption. | The goal decides the primitive: a signature shows origin and integrity, and everyone can read and verify. | CO2 | Huang2026Dissertation (one example in a theme named by 6 of 12 instructors; two of the 12 explain signatures as encryption themselves; pilot, 6 of 14 students; class of 89, mostly business, social science and arts students without prior teaching: 30 % of the choices in one level of a game were signatures where encryption was expected, and 93.2 % passed that level within two attempts); Geels2024Signatures (users, 20, abstract) | (b), the best supported row here | Varies: the goal (nobody else may read; everyone may check who wrote it). Invariant: the message, the two persons and their key pairs. | The same message, once secret and once public but signed. |
| Whose key is used, and which half of the pair? | Every person has a pair, and each operation uses a certain person's half. | CO2 | Huang2026Dissertation (one example in a theme named by 4 of 12 instructors, and interviews on an earlier game) | (b) | Varies: the operation (encrypt, decrypt, sign, verify). Invariant: the two persons. Then the direction of the message varies. | Alice sends to Bob, encrypted against signed: which of the four keys is used? |
| Asymmetric encryption is chosen where a shared key exists, and the reverse. People's own models are symmetric. | Which keys the parties have already. | CO4 | Huang2026Dissertation (the same class of 89, choices during the game: 37.5 % of the wrong kind where symmetric was expected, 45.8 % where asymmetric was; the scenarios may themselves have confused); WuZappala2018Tree (US adults, 19) | (b) | Varies: whether the two share a key. Invariant: message and goal. | Two colleagues with a shared key against two strangers. |
| What the private key does after signing: a lost key is thought to make old signatures impossible to verify. | The private key stays with its owner, and the public key alone verifies. | CO2 | Shittu2026CommitSigning (students, 22: 10 with some misconception about signatures or keys, 3 with this one); related: Lassak2021WebAuthn (crowdworkers, 42: 67 % thought that their fingerprint or face is sent to the website; this is about biometrics, not the private key) | (b), few persons | Varies: what happens to the private key (kept, lost, leaked). Invariant: a signature made before. | A lost key against a leaked key. |
| Encryption is thought to be enough; that the public key must be the right person's is not mentioned. | A public key has to be authentic, otherwise a man in the middle can replace it. | CO4 | Krombholz2019HTTPS (none of 18 users named server authentication; of all 30, one drew where the key comes from); Huang2026Dissertation (certificates are one example in a theme named by 4 of 12 instructors); BonehShoup2023 for the subject. Silence in an interview is weak evidence. | (b), weak | Varies: how the public key arrived (from the person, over the network, with a certificate). Invariant: the encryption and the message. | The adversary only listens, against the adversary who can replace messages in a Diffie-Hellman exchange. |
| None found: Diffie-Hellman. | Both contribute, and the shared key never travels. | CO2 | None found. Lodi2022Grade10 taught it to 14 pupils and reports no result per concept. | (c) | Varies: what is sent and what is kept. Invariant: the two persons and the listener. | What a listener has afterwards against what each party has. |
| None found: hardness assumptions and proofs by reduction. | Security rests on a problem that is assumed, not proved, to be hard. | CO2 | None found. | (c) | Varies: the direction of the claim (who breaks the scheme solves the problem; who solves the problem breaks the scheme). Invariant: scheme and problem. | The two directions of one reduction. |

## Topic 5: Applied hash functions

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| What a salt is for. A salt is unknown, or used with the same value for everyone. | What the salt changes: equal passwords get different digests, so work done in advance or for one user is of no use for the next. | CO2 | Naiakshina2017Password (students, 20: nine could not define a salt); Hazhirpasand2021Hurdles (posts by developers); Egele2013Misuse (1,574 of 11,748 apps with a static salt: errors in code) | (b) | Varies: the salt (none, the same for all, one per user). Invariant: two users with the same password and the hash function. | One salt for all against one per user, when the file has leaked. |
| Secure storage is taken to mean strong passwords or an encrypted connection. | Which adversary: the one who has the server's file, not the one who listens. | CO4 | Naiakshina2017Password (some of 20 students; none of the 10 who were not told to store securely did so) | (b), small | Varies: where the adversary is (on the network, in the database). Invariant: password and server. | What TLS and what password hashing help against. |
| Without examples, developers choose insecure values for the salt, the number of iterations and the key length. That a salt need not be secret: none found. | The salt is public; the cost per guess is what protects a weak password. | CO3 | Tupsamudre2020SAST (developers, 8, abstract). BonehShoup2023 for the salt. | (b), weak: choices in code; (c) for the public salt | Varies: the cost of one guess. Invariant: password, salt and leaked file. | A leaked salt against a fast hash function. |
| None found: commitments. | Hiding protects against the recipient, binding against the sender. | CO2 | None found. BonehShoup2023 for the subject. | (c) | Varies: who cheats. Invariant: the commitment scheme. Then the randomness is left out. | A bid committed to with and without a random value. |
| None found: Merkle trees. | What the verifier has to hold and what the prover sends. | CO2 | None found. | (c) | Varies: which leaf is asked for, then the number of leaves. Invariant: the root. | Checking one file with the root against checking it with a list of all digests. |

## Topic 6: Zero-knowledge proofs

No study of what learners find difficult was found, so every row is (c).
The order is ours.

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| None documented: the three properties. | Who each property protects, and against whom: completeness (both honest), soundness (the prover cheats), zero knowledge (the verifier is curious). | CO2 | None found. | (c) | Varies: who deviates. Invariant: the protocol. | One protocol with a changed step: which property is lost? |
| None documented: the simulator. | Zero knowledge means that the transcript could have been made without the secret. | CO2 | None found. BonehShoup2023 for the subject. | (c) | Varies: whether the challenge is known in advance. Invariant: the transcript that comes out. | A transcript from the prover against one from the simulator. |
| None documented: why the simulator does not break soundness. | The order of the messages: who chooses the challenge, and when. | CO2 | None found. | (c) | Varies: the order. Invariant: the three values. | The same three values made in two orders. |

## Topic 7: Randomness, side channels, multi-party computation, protocols

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| Multi-party computation: people cannot say what it does, and feel safe for reasons that do not hold, for example because the result is an aggregate. | What the result itself reveals, as distinct from what the computation reveals. | CO4 | Kacsmar2023PrivateComputation (public, 22; concrete scenarios helped) | (b), not students | Varies: the function computed (sum of two, sum of many). Invariant: the protocol and the inputs. | The sum of two salaries against the sum of a hundred. |
| Randomness is confused with encryption or hashing; generators are started from a fixed value. | Unpredictable to the adversary, not only random to look at. | CO2 | Huang2026Dissertation (one example in a theme named by 6 of 12 instructors); Egele2013Misuse (1,629 of 11,748 apps with a fixed seed: errors in code) | (b), weak | Varies: the seed (fixed, the time, from the operating system). Invariant: the generator. | Two outputs that look alike, where the adversary knows one seed. |
| Side channels: constant-time code is thought to be easy, or to need no test. | An implementation leaks what the algorithm does not. | CO4 | Jancar2022Timing (developers of cryptographic libraries, 44, some of them). No study of learners found. | (b), weak: experts | Varies: whether time depends on the secret. Invariant: input, output and algorithm. | Two implementations with the same output. |
| None found: replay and freshness. | An authentic message can be old. | CO4 | None found. BonehShoup2023 for the subject. | (c) | Varies: whether the message holds something new from the recipient. Invariant: message, key and MAC. | A payment order sent once and the same bytes sent again. |
| None found: honest but curious against malicious parties. | What the parties are allowed to do, which is part of every claim. | CO4 | None found in this setting. See the row on the adversary in topic 1. | (c) | Varies: the party's behaviour. Invariant: the protocol. | One party who saves everything against one who sends false values. |

## Topic 8: Quantum computers and cryptography

| Difficulty or misconception | Aspect it points to | Outcome | Evidence | Kind | Suggested variation | What a diagnostic question could contrast |
|---|---|---|---|---|---|---|
| A quantum computer with N qubits is thought to give out more than N bits. | What a measurement gives, as distinct from what the state holds. | none | HuLiSingh2024 (35 and 18 students of physics and quantum computing: average scores of 54 % and 61 % after lectures, 97 % and 89 % after a tutorial; no control group) | (b) | Varies: before and after the measurement. Invariant: the N qubits. | The numbers needed to describe the state against the bits read out. |
| Quantum computers are overestimated: they break everything, symmetric encryption too. | The structure of the problem decides the speed-up: large gains are known only for problems with the right structure, such as factoring (Aaronson2021 in `ltnotes.bib` of the quantum lecture). | CO4 | Kunde2024QuantumMisconceptions (experts and students, 19: 5 overestimated them and 11 had heard others do so; one thought that methods like Shor's may work on symmetric encryption; three made no difference between symmetric and asymmetric. **Against**: four said that symmetric encryption stays secure, and others underestimated the machines); Huang2026Dissertation (instructors on students) | (b), exploratory | Varies: the kind of cryptography. Invariant: the quantum computer. | RSA against AES under the same machine. |
| No need for new cryptography yet. | What has to stay secret for long can be recorded today and decrypted later; a login only has to hold today. | CO4 | Kunde2024QuantumMisconceptions (4 of 19) | (b), small | Varies: the goal (secrecy for 20 years, login today). Invariant: the year when the machine exists. | A medical record sent today against a login today. |
| Post-quantum and quantum cryptography are used as synonyms. | Who has the quantum computer: only the adversary, or the parties too. | CO1 | Kunde2024QuantumMisconceptions (8 of 19) | (b), small | Varies: who has quantum equipment. Invariant: the message and the goal. | ML-KEM against quantum key distribution. |
| A quantum computer is thought to follow every path at the same time. | A measurement gives one answer, and the algorithm has to make the right one likely (Aaronson2021, as above). | none | Meyer2023Hype, as in topic 2. | (b), weak: an instructor's word | Varies: whether the algorithm changes the amplitudes before the measurement. Invariant: the search and the number of possible answers. | One measurement right after all keys have been put in superposition against one after Grover's algorithm. |

**The search behind "none found" in topics 3 to 8.** The
session `tilkry-ca-gaps38` ran one query for each of eight groups of
concepts together with words for misconceptions and understanding, on the
same five databases as above and on the same day:

| Concepts | OpenAlex | Scopus | Web of Science | arXiv | Semantic Scholar |
|---|---|---|---|---|---|
| Hash functions, MACs | 23 | 17 | 5 | 1 | 31 |
| Password hashing, commitments, Merkle trees | 13 | 2 | 0 | 1 | 9 |
| Public keys, signatures, Diffie-Hellman | 145 | 103 of 105 | 32 | 5 | 147 |
| Zero-knowledge proofs | 18 | 13 of 15 | 8 | 1 | 15 |
| Multi-party computation, secret sharing | 37 of 38 | 18 of 19 | 5 | 2 | 40 |
| Protocols, replay | 115 | 76 | 35 | 2 | 92 |
| Side channels | 33 | 25 of 26 | 7 | 2 | 34 of 35 |
| Proofs, assumptions, random numbers | 12 | 17 | 3 | 3 | 24 of 25 |

They gave 623 records. All titles were read, and the abstracts of about 27
that could be about learners. The session `tilkry-ca-topics` (2,615
records, the 245 best placed screened) asked for the same concepts together
with students and teaching. What it gives on zero knowledge, hash
functions, commitments, secret sharing, protocols and side channels is
tools, games and courses, not difficulties. A search by meaning for
learners' difficulties with zero-knowledge proofs, commitments or
multi-party computation, and one on hash functions, MACs and salts, gave
only constructions and overviews among the first 42 of 50 works.

"None found" means none in these searches: in English, in titles and
abstracts, and for topics 3 to 8 mostly read as titles. Quantum search is
covered by the session `tilkry-ca-gaps2`, see topic 2.

## Quizzes before the lecture: for and against

**For.**

- Questions before instruction improve memory of what they asked about: in
  two meta-analyses by g = 0.54 (StHilaire2023Prequestion) and g = .66
  (KingShepard2025Prequestions). The second found no significant
  difference between schools, 0.62, and laboratories, 0.71.
- In the largest classroom experiment found, the gain was small: 73.7 %
  against 68.8 % in 30 classes with 1,571 students (Motz2026ManyClasses).
- True-false statements before a text helped later recall as much as the
  same statements after it, in three laboratory experiments with a final
  test after five minutes (JamesStorm2025Intrusions).
- In one course related questions gained as well, 0.85 against 0.77 for the
  control questions (SoderstromBjork2023Pretesting).
- Judging each statement true or false identifies students with
  misconceptions more accurately than choosing one option
  (BrassilCouch2019MTF, 194 students). Nearly half of
  those who choose the right option probably misjudge another
  (Couch2018MTF, abstract).

**Against.**

- The gain does not spread to the rest of the material: g = 0.04 and
  g = .01 in the same meta-analyses. What the quiz leaves out gets no help
  from it.
- One course in engineering found no gain (Geller2017Prequestions), and one
  in psychology almost none after a week (Carpenter2018Prequestions,
  abstract).
- It helps those who know less the least, and after the questions more
  students never started the video: 21.6 % against 16.5 %
  (Motz2026ManyClasses).
- Wrong options can be learnt as facts (RoedigerMarsh2005Lures, abstract).
  The gain from being tested is larger (Marsh2007Consequences). These
  studies tested after the reading. With true-false statements before it,
  false statements returned in 13 % of the answers, against 19 % when the
  test came after, both without feedback (JamesStorm2025Intrusions).
- True-false statements could draw too many "true" answers. The paper that
  raises this found a "very minimal effect" in its own data
  (BrassilCouch2019MTF), so it weighs little.

**Feedback before the lecture: the studies disagree.**

- *It helps, for what was asked.* In one meta-analysis the gain was
  g = 1.25 with feedback and .60 without, and none in either case for the
  rest. The authors warn that students may only have memorised the answer
  (KingShepard2025Prequestions). An experiment found the same pattern
  (PanSana2021Pretesting). Feedback with the right information removed the
  harm of false statements (JamesStorm2025Intrusions).
- *It does not help, or harms.* Students who knew little remembered most
  without feedback (Huangfu2026Prequestions, 352 students, abstract). Sana
  et al. (2020) found worse results with immediate feedback, as reported by
  SoderstromBjork2023Pretesting; we have not read that study.
- *The gains above were measured without feedback*, except that g = .66
  pools comparisons with and without it. Motz2026ManyClasses,
  SoderstromBjork2023Pretesting and Geller2017Prequestions gave none, and
  StHilaire2023Prequestion left out studies that did.
- *We read no study of a quiz that is repeated until all is right.*
- ButlerRoediger2008Feedback, often cited for feedback, tested after the
  reading, and does not settle the question before a lecture.

**What follows for us** (our inference): one question for every aspect that
the lecture treats; about as many false statements as true; and the first
attempt before the lecture, since it is the only one that shows what the
student thought. If feedback is given, it should say why a false statement
is false (JamesStorm2025Intrusions). Whether it should come at once or
after the lecture is not settled: SoderstromBjork2023Pretesting calls the
role of feedback after a pretest "an open question".

## Gaps: where we found no studies

These hold only for the searches described here, which left out IEEE Xplore
and searched DBLP by title only. Search IEEE Xplore, and read
Kuzminykh2021Threshold in full, before any claim to be first.

1. **Critical aspects of cryptography.** No study with variation theory or
   phenomenography was found (session `tilkry-ca-vt`; the 105 best placed
   records screened).
2. **Topics where we found no data on learners:** zero-knowledge proofs,
   commitments, Merkle trees, the properties of hash functions, MACs
   against hash functions, Diffie-Hellman, perfect secrecy, nonces,
   definitions of security, hardness assumptions and reductions, replay,
   the cost of a quantum key search, and why a cipher with many keys can
   be broken (sessions `tilkry-ca-gaps12`, `-gaps2`, `-gaps38` and
   `-topics`).
3. **Only users, developers or experts:** Kerckhoffs' principle, metadata
   (school pupils), multi-party computation, side channels, authentic
   public keys.
4. **Only small student groups:** signatures and keys (22 computer science
   students; 14 in a pilot; 89 non-computer-science students choosing in a
   game), password hashing (20), quantum computers and cryptography (19, of
   whom not all students).
5. **How common a misconception is among students.** The largest interview
   study lists kinds without counts (Thompson2018Misconceptions).
6. **Whether teaching changes it.** Of the measures before and after that
   we found, three have no control group (Huang2026Dissertation,
   Schaewitz2022School, HuLiSingh2024). One has: 61 users of a messaging
   app, half of them with short texts on encryption in the app, and no
   evidence that their mental models improved (Akgul2021Messages). They
   were not students, and the texts were not a lecture.

A contribution within reach: the first attempts of about 80 students a
year, per statement and per aspect, over all topics. That gives numbers for
points 2 to 5. The closest precedent for the method is Fard2026DCM, where
four critical aspects were the attributes of a test (mathematics, grade 6,
abstract).

## How such a study can be designed

- **Measure with the first attempt.** With retakes until 100 % the last
  attempt is the same for everybody. What retakes do to exams is not
  settled. In one course many retakes went with lower exam results
  (SharminHe2026Checkpoint, abstract; an association). In another, exams
  went better after the quizzes got unlimited attempts instead of one
  (Davis2020Attempts, abstract; two cohorts compared). The number of
  attempts and the statements that stay wrong are data; the final score is
  not.
- **Use a sibling question after the lecture and one at the end.** The same
  question again measures memory of the answer. New questions on the same
  concept gave a gain that lasted to the exam in two courses
  (MillarManoharan2021Repeat).
- **Do not assume that siblings are equally hard.** Rewritten questions
  differed for 235 pupils (Parker2022Isomorphic, abstract). Give half the
  students version A before and B after, and the other half the reverse.
  Then a difference between the versions does not look like learning.
- **What a class before and after can show.** With one group a change is
  seen, but not that the lecture caused it (Bierer2025OneGroup): the
  students also read, take the quiz again and grow used to the format.
- **A comparison without a control group of students (not planned).** The
  questions could be the control. Each student would meet some aspects in
  the quiz before the lecture and others only after, drawn by lot. Both
  Motz2026ManyClasses and SoderstromBjork2023Pretesting compared students
  with themselves. We do not plan this, since the quiz has one question for
  every aspect. Without it, the study can describe what students think
  before and after, but not what the quiz or the lecture caused.
- **Analyse statements, not question scores.** All-or-nothing scoring of
  four statements is less reliable than partial credit, 0.70 against 0.75
  (Lahner2017MTF). The grade can stay all-or-nothing, while the analysis
  uses each statement.
- **What 80 students allow.** A share of 50 % has a 95 % interval of about
  11 percentage points either way (our calculations, for the worst case).
  If 78 % consent, 62 students remain and the interval is 12. With two
  versions of a question there are 40 students per version: 15 points for
  each, and 22 for a difference between the halves. That is enough to see a
  common misconception and too little to compare similar questions. The
  values that a diagnostic model gives to single items are not reliable at
  20 to 160 students (OkaOkada2022SmallDCM, simulation). Methods without a
  parametric model are preferred for 30 to 50 and parametric ones for 200 to
  500 (Maas2022DCM, citing another study). So: shares and intervals per
  statement first, a model only when several years are put together.
- **Keep the questions unchanged between years**, otherwise the years cannot
  be put together. Change a question only as a new version with its own
  name.
- **Check that the question measures the aspect.** Let a few students think
  aloud over the questions. Fard2026DCM did so, and reports that it is hard
  to turn critical aspects into questions (abstract).
- **Threats to name in the paper:** one course and one teacher; a voluntary
  sample (78 % took part in BrassilCouch2019MTF); help from others or from
  AI at home; guessing, since a true-false statement is right half the time
  by chance; and a teacher who grades and studies the same students.

## Research on one's own students in Sweden

Read on 23 December 2026. This is a summary of the rules, not a legal
assessment; KTH, as the research principal, decides.

- **Is review by the authority required?** The act covers research that
  processes sensitive personal data or data on offences, involves a
  physical intervention, uses a method that aims to affect the participants
  physically or psychologically, carries an obvious risk of harm, or uses
  biological material (EthicsReviewAct2003, sections 3 and 4). Our reading
  is that quiz answers on cryptography are not sensitive data in
  themselves. Comparing two ways of teaching would raise the question
  whether the method "aims to affect" the participants. The authority gives
  no advance ruling on whether to apply; KTH has to decide (EPM2026FAQ). We
  did not search decisions or case law.
- **Dependence.** The criteria are the same when participants depend on the
  researcher, but KTH asks for careful weighing. A group without experience
  of such cases should ask colleagues, the faculty council's ethics
  committee or the research support (KTHEthicsFAQ). The information must
  address the relation, for teacher and pupil too (EPM2026FAQ).
- **Advisory opinion.** For a study outside the act the authority can give
  one, which journals may ask for. It is only a cursory review and does not
  try the study on its merits. It must be sought while the study is
  planned. If a study turns out to need approval, what was collected before
  the approval cannot be used (EPM2026FAQ). So the assessment, in writing,
  comes before the first quiz whose answers are to be used.
- **Legal basis in data protection.** Consent is a weak basis when the
  person depends on the controller (IMY2026Research, KTHLibraryData). A
  state university can instead rely on a task in the public interest.
  In our reading, consent to take part is then a separate matter of
  research ethics.
- **The law changes on 1 July 2027.** Research on sensitive data then needs
  no review in some cases, for example when adults give the data themselves
  after consent and the risk is slight, but the assessment has to be
  documented (EthicsReviewAct2003, sections 6 a and 6 b).
- **Student theses.** A thesis done only within first- or second-level
  education is not research in the sense of the act. If its data is to be
  used in a paper, that exception does not cover it (EPM2026FAQ).
